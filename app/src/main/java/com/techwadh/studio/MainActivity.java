package com.techwadh.studio;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.util.Base64;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.content.SharedPreferences;
import android.util.Log;
import android.webkit.*;
import android.widget.*;
import androidx.webkit.WebViewCompat;
import androidx.webkit.WebViewFeature;
import com.chaquo.python.Python;
import com.chaquo.python.android.AndroidPlatform;
import org.json.JSONObject;
import java.io.*;
import java.util.Collections;
import java.util.concurrent.Executors;
import java.util.concurrent.ExecutorService;

public final class MainActivity extends Activity {
    private static final int PICK=100, SAVE=101, MAX=48*1024*1024;
    private static final ExecutorService EXEC=Executors.newSingleThreadExecutor();
    private FrameLayout root;
    private WebView web;
    private String origin;
    private PremiumControls premium;
    private SharedPreferences displayPrefs;
    private boolean immersive, compact;
    private ValueCallback<Uri[]> picker;
    private View custom;
    private WebChromeClient.CustomViewCallback customCallback;
    private File temp;
    private OutputStream stream;
    private int expected, received;
    private boolean saving;
    private String fileName, mime;

    @Override public void onCreate(Bundle b) {
        super.onCreate(b);
        displayPrefs=getSharedPreferences("tw-display",MODE_PRIVATE);
        immersive=displayPrefs.getBoolean("immersive",false);
        compact=displayPrefs.getBoolean("compact",false);
        root=new FrameLayout(this); root.setBackgroundColor(0xff0c111c); setContentView(root);
        if(Build.VERSION.SDK_INT>=30){
            getWindow().setDecorFitsSystemWindows(false);
            root.setOnApplyWindowInsetsListener((v,i)->{android.graphics.Insets in=i.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());v.setPadding(in.left,in.top,in.right,in.bottom);if(immersive&&!i.isVisible(WindowInsets.Type.statusBars())&&!i.isVisible(WindowInsets.Type.navigationBars()))Log.d("TWDisplay","System bars hidden");if(!immersive&&i.isVisible(WindowInsets.Type.statusBars())&&i.isVisible(WindowInsets.Type.navigationBars()))Log.d("TWDisplay","System bars visible");return i;});
        }
        message("TECHWADH V14\nStarting private workspace…");
        applyDisplay();
        EXEC.execute(()->{
            try {
                if(!Python.isStarted()) Python.start(new AndroidPlatform(getApplicationContext()));
                JSONObject data=new JSONObject(Python.getInstance().getModule("android_runtime").callAttr("start",getFilesDir().getAbsolutePath(),getApplicationInfo().nativeLibraryDir+"/libtwffmpeg.so").toString());
                runOnUiThread(()->{if(!isFinishing()&&!isDestroyed())try{launch(data);}catch(Exception e){message("Workspace could not initialize. Restart TECHWADH.");}});
            } catch(Exception e){runOnUiThread(()->{if(!isFinishing()&&!isDestroyed())message("Embedded Python startup failed. Restart TECHWADH.");});}
        });
    }
    private void message(String s){root.removeAllViews();TextView t=new TextView(this);t.setText(s);t.setTextColor(Color.WHITE);t.setTextSize(20);t.setGravity(android.view.Gravity.CENTER);t.setPadding(24,24,24,24);root.addView(t,new FrameLayout.LayoutParams(-1,-1));}
    private boolean local(Uri u){return u!=null&&origin!=null&&origin.equals(u.getScheme()+"://"+u.getEncodedAuthority());}
    private boolean page(Uri u){return local(u)&&("/".equals(u.getPath())||"/legacy".equals(u.getPath()))&&u.getQuery()==null;}
    private void launch(JSONObject d)throws Exception{
        String url=d.getString("url"); origin=url.substring(0,url.length()-1);
        root.removeAllViews(); web=new WebView(this);web.setBackgroundColor(0xff0c111c);web.setOverScrollMode(View.OVER_SCROLL_NEVER);root.addView(web,new FrameLayout.LayoutParams(-1,-1));root.requestApplyInsets();
        WebView.setWebContentsDebuggingEnabled(false);
        premium=new PremiumControls(this,web);
        WebSettings s=web.getSettings();s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);s.setAllowFileAccess(false);s.setAllowContentAccess(false);s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);s.setJavaScriptCanOpenWindowsAutomatically(false);s.setSupportMultipleWindows(false);s.setMediaPlaybackRequiresUserGesture(true);
        CookieManager cm=CookieManager.getInstance();cm.setAcceptCookie(true);cm.setAcceptThirdPartyCookies(web,false);
        if(WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)){
            WebViewCompat.addWebMessageListener(web,"TWPremium",Collections.singleton(origin),(v,m,o,main,reply)->{if(main&&local(o)&&page(Uri.parse(v.getUrl()==null?"":v.getUrl()))){String x=m.getData();if("click".equals(x))premium.click();else if("settings".equals(x))premium.settings();else if("hardware".equals(x))premium.hardware();else if("fullscreen".equals(x))setWorkspaceImmersive(!immersive);else if("compact".equals(x)){compact=!compact;displayPrefs.edit().putBoolean("compact",compact).apply();syncDisplay();}}});
            WebViewCompat.addWebMessageListener(web,"TWExport",Collections.singleton(origin),(v,m,o,main,reply)->{if(main&&local(o)&&page(Uri.parse(v.getUrl()==null?"":v.getUrl())))export(m.getData());});
        }
        web.setWebViewClient(new WebViewClient(){
            @Override public void onPageFinished(WebView v,String url){if(page(Uri.parse(url))){premium.sync();syncDisplay();applyDisplay();}}
            @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){
                Uri u=r.getUrl();if(!r.isForMainFrame())return !("about".equals(u.getScheme())||"data".equals(u.getScheme())||"blob".equals(u.getScheme()));
                if(page(u))return false;
                if(r.hasGesture()&&"https".equals(u.getScheme())&&u.getHost()!=null){new AlertDialog.Builder(MainActivity.this).setMessage("Open external site in your browser?\n"+u.getHost()).setNegativeButton("Cancel",null).setPositiveButton("Open",(a,b)->{try{startActivity(new Intent(Intent.ACTION_VIEW,u));}catch(Exception e){toast("No browser available");}}).show();}
                return true;
            }
            @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){Uri u=r.getUrl();String scheme=u.getScheme();if(local(u)||"data".equals(scheme)||"blob".equals(scheme)||"about".equals(scheme))return null;return new WebResourceResponse("text/plain","UTF-8",403,"Blocked",Collections.emptyMap(),new ByteArrayInputStream(new byte[0]));}
            @Override public void onReceivedSslError(WebView v,SslErrorHandler h,android.net.http.SslError e){h.cancel();}
            @Override public void onReceivedError(WebView v,WebResourceRequest r,WebResourceError e){if(r.isForMainFrame())toast("Workspace connection failed. Reopen TECHWADH.");}
        });
        web.setWebChromeClient(new WebChromeClient(){
            @Override public boolean onShowFileChooser(WebView v,ValueCallback<Uri[]> cb,FileChooserParams p){if(picker!=null)picker.onReceiveValue(null);picker=cb;Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT);i.setType("*/*");i.addCategory(Intent.CATEGORY_OPENABLE);i.putExtra(Intent.EXTRA_ALLOW_MULTIPLE,p.getMode()==FileChooserParams.MODE_OPEN_MULTIPLE);try{startActivityForResult(i,PICK);}catch(Exception e){picker=null;cb.onReceiveValue(null);}return true;}
            @Override public void onPermissionRequest(PermissionRequest r){r.deny();}
            @Override public void onGeolocationPermissionsShowPrompt(String o,GeolocationPermissions.Callback cb){cb.invoke(o,false,false);}
            @Override public void onShowCustomView(View v,CustomViewCallback cb){if(custom!=null){cb.onCustomViewHidden();return;}custom=v;customCallback=cb;web.setVisibility(View.GONE);root.addView(v,new FrameLayout.LayoutParams(-1,-1));}
            @Override public void onHideCustomView(){exitFull();}
        });
        web.setDownloadListener((u,a,c,m,n)->toast("Use the in-app export button. Unsupported direct download."));
        cm.setCookie(url,"TWSession="+d.getString("session")+"; Path=/; HttpOnly; SameSite=Strict",ok->{if(!isFinishing()&&!isDestroyed()){if(Boolean.TRUE.equals(ok))web.loadUrl(url);else message("Private session could not initialize.");}});
    }
    private void setWorkspaceImmersive(boolean enabled){
        immersive=enabled;
        Log.d("TWDisplay","Workspace immersive requested: "+enabled);
        displayPrefs.edit().putBoolean("immersive",enabled).apply();
        applyDisplay();syncDisplay();
    }
    @SuppressWarnings("deprecation")
    private void applyDisplay(){
        if(Build.VERSION.SDK_INT>=30){
            WindowInsetsController controller=getWindow().getInsetsController();
            if(controller!=null){
                if(immersive){
                    controller.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
                    controller.hide(WindowInsets.Type.systemBars());
                }else controller.show(WindowInsets.Type.systemBars());
            }
        }else{
            getWindow().getDecorView().setSystemUiVisibility(immersive?
                View.SYSTEM_UI_FLAG_FULLSCREEN|View.SYSTEM_UI_FLAG_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY:0);
        }
        if(root!=null)root.requestApplyInsets();
    }
    private void syncDisplay(){
        if(web!=null&&page(Uri.parse(web.getUrl()==null?"":web.getUrl())))
            web.evaluateJavascript("typeof window.twDisplaySync==='function'?(window.twDisplaySync("+immersive+","+compact+"),true):false",result->Log.d("TWDisplay","Workspace display sync: "+result));
    }
    @Override public void onWindowFocusChanged(boolean hasFocus){
        super.onWindowFocusChanged(hasFocus);
        if(hasFocus&&displayPrefs!=null&&immersive)applyDisplay();
    }
    private void toast(String s){Toast.makeText(this,s,Toast.LENGTH_LONG).show();}
    private void exitFull(){if(custom==null)return;root.removeView(custom);custom=null;web.setVisibility(View.VISIBLE);if(customCallback!=null)customCallback.onCustomViewHidden();customCallback=null;}
    @Override public void onBackPressed(){if(custom!=null){exitFull();return;}if(immersive){setWorkspaceImmersive(false);return;}if(web!=null&&web.canGoBack()){web.goBack();return;}super.onBackPressed();}
    private void clearExport(){try{if(stream!=null)stream.close();}catch(IOException ignored){}stream=null;if(temp!=null)temp.delete();temp=null;received=expected=0;saving=false;}
    private void export(String payload){
        try{
            if(payload==null||payload.length()>250000)throw new IOException();
            JSONObject j=new JSONObject(payload);String type=j.getString("type");
            if(saving){if(type.equals("begin"))toast("Finish the previous save first.");return;}
            switch(type){
                case "begin":clearExport();expected=j.getInt("size");if(expected<1||expected>MAX)throw new IOException();fileName=j.getString("name").replaceAll("[^A-Za-z0-9._-]","_");if(fileName.isEmpty()||fileName.equals(".")||fileName.equals("..")||fileName.length()>100)fileName="TECHWADH-export.bin";mime=j.optString("mime","application/octet-stream");if(!mime.matches("[a-zA-Z0-9.+-]+/[a-zA-Z0-9.+-]+"))mime="application/octet-stream";temp=File.createTempFile("tw-export-",".tmp",getCacheDir());stream=new BufferedOutputStream(new FileOutputStream(temp));break;
                case "chunk":if(stream==null)throw new IOException();byte[] data=Base64.decode(j.getString("data"),Base64.DEFAULT);if(data.length==0||data.length>131072||received+data.length>expected)throw new IOException();stream.write(data);received+=data.length;break;
                case "end":if(stream==null||received!=expected)throw new IOException();stream.close();stream=null;saving=true;Intent i=new Intent(Intent.ACTION_CREATE_DOCUMENT);i.addCategory(Intent.CATEGORY_OPENABLE);i.setType(mime);i.putExtra(Intent.EXTRA_TITLE,fileName);startActivityForResult(i,SAVE);break;
                case "abort":clearExport();break;
                default:throw new IOException();
            }
        }catch(Exception e){clearExport();toast("Export failed; no success reported.");}
    }
    @Override protected void onActivityResult(int req,int result,Intent d){
        super.onActivityResult(req,result,d);
        if(req==PICK&&picker!=null){java.util.ArrayList<Uri> list=new java.util.ArrayList<>();if(result==RESULT_OK&&d!=null){if(d.getClipData()!=null){for(int k=0;k<d.getClipData().getItemCount()&&k<20;k++){Uri u=d.getClipData().getItemAt(k).getUri();if(u!=null&&"content".equals(u.getScheme()))list.add(u);}}else if(d.getData()!=null&&"content".equals(d.getData().getScheme()))list.add(d.getData());}picker.onReceiveValue(list.isEmpty()?null:list.toArray(new Uri[0]));picker=null;}
        if(req==SAVE&&saving){if(result!=RESULT_OK||d==null||d.getData()==null||!"content".equals(d.getData().getScheme())){clearExport();return;}File src=temp;Uri dst=d.getData();temp=null;saving=false;EXEC.execute(()->{boolean ok=false;try(InputStream in=new FileInputStream(src);OutputStream out=getContentResolver().openOutputStream(dst,"w")){if(out==null)throw new IOException();byte[] buf=new byte[65536];int n;while((n=in.read(buf))!=-1)out.write(buf,0,n);out.flush();ok=true;}catch(Exception e){ok=false;}finally{src.delete();}boolean good=ok;runOnUiThread(()->toast(good?"Export saved":"Export failed; selected file may be incomplete"));});}
    }
    @Override protected void onStop(){if(premium!=null)premium.stopTorch();super.onStop();}
    @Override protected void onDestroy(){if(premium!=null)premium.release();if(picker!=null){picker.onReceiveValue(null);picker=null;}clearExport();if(web!=null){exitFull();web.destroy();web=null;}super.onDestroy();}
}
