package com.techwadh.studio;

import android.Manifest;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.Context;
import android.content.Intent;
import android.content.IntentFilter;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.hardware.camera2.CameraCharacteristics;
import android.hardware.camera2.CameraManager;
import android.os.BatteryManager;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.os.VibrationEffect;
import android.os.Vibrator;
import android.view.HapticFeedbackConstants;
import android.view.SoundEffectConstants;
import android.webkit.WebView;
import android.widget.Toast;

final class PremiumControls {
    private final Activity activity;
    private final WebView web;
    private final SharedPreferences prefs;
    private final Handler handler=new Handler(Looper.getMainLooper());
    private CameraManager camera;
    private String activeTorch;
    private long lastClick;
    PremiumControls(Activity a,WebView w){activity=a;web=w;prefs=a.getSharedPreferences("tw-feedback",Context.MODE_PRIVATE);}
    void click(){
        long now=android.os.SystemClock.elapsedRealtime();if(now-lastClick<70)return;lastClick=now;
        if(prefs.getBoolean("haptic",true))web.performHapticFeedback(HapticFeedbackConstants.KEYBOARD_TAP);
        if(prefs.getBoolean("sound",true))web.playSoundEffect(SoundEffectConstants.CLICK);
    }
    void settings(){
        String[] keys={"haptic","sound","animation"};boolean[] enabled={prefs.getBoolean(keys[0],true),prefs.getBoolean(keys[1],true),prefs.getBoolean(keys[2],true)};
        new AlertDialog.Builder(activity).setTitle("TECHWADH · Touch feedback").setMultiChoiceItems(new String[]{"Touch haptic","Click sound (system setting)","Click animation"},enabled,(d,i,on)->{prefs.edit().putBoolean(keys[i],on).apply();sync();}).setPositiveButton("Done",null).show();
    }
    void sync(){web.evaluateJavascript("document.documentElement.classList.toggle('tw-motion-off',"+(!prefs.getBoolean("animation",true))+")",null);}
    void hardware(){
        new AlertDialog.Builder(activity).setTitle("Android Lab · Native tools").setItems(new String[]{"Battery status","Device information","Vibrate · 350 ms","Flashlight · 650 ms"},(d,i)->{
            if(i==0)battery();else if(i==1)show("Device",Build.MANUFACTURER+" "+Build.MODEL+"\nAndroid "+Build.VERSION.RELEASE+" · SDK "+Build.VERSION.SDK_INT+"\nABI: "+android.text.TextUtils.join(", ",Build.SUPPORTED_ABIS));
            else if(i==2)new AlertDialog.Builder(activity).setMessage("Vibrate this device for 350 ms?").setNegativeButton("Cancel",null).setPositiveButton("Vibrate",(x,y)->vibrate()).show();
            else new AlertDialog.Builder(activity).setMessage("Pulse this device's flashlight for 650 ms? Turn off any existing flashlight first.").setNegativeButton("Cancel",null).setPositiveButton("Pulse",(x,y)->torch()).show();
        }).setNegativeButton("Close",null).show();
    }
    private void show(String title,String text){if(!activity.isFinishing())new AlertDialog.Builder(activity).setTitle(title).setMessage(text).setPositiveButton("OK",null).show();}
    private void battery(){Intent b=activity.registerReceiver(null,new IntentFilter(Intent.ACTION_BATTERY_CHANGED));if(b==null){show("Battery","Unavailable");return;}int l=b.getIntExtra(BatteryManager.EXTRA_LEVEL,-1),s=b.getIntExtra(BatteryManager.EXTRA_SCALE,-1),t=b.getIntExtra(BatteryManager.EXTRA_TEMPERATURE,-9999);show("Battery",(l>=0&&s>0?Math.round(l*100f/s)+"%":"Unavailable")+"\nTemperature: "+(t==-9999?"Unavailable":t/10f+" °C"));}
    private void vibrate(){try{Vibrator v=(Vibrator)activity.getSystemService(Context.VIBRATOR_SERVICE);if(v==null||!v.hasVibrator())throw new IllegalStateException();if(Build.VERSION.SDK_INT>=26)v.vibrate(VibrationEffect.createOneShot(350,VibrationEffect.DEFAULT_AMPLITUDE));else v.vibrate(350);show("Vibration","Pulse requested; verify physical response.");}catch(Exception e){show("Vibration","Unavailable on this device.");}}
    private void torch(){
        if(activity.checkSelfPermission(Manifest.permission.CAMERA)!=PackageManager.PERMISSION_GRANTED){activity.requestPermissions(new String[]{Manifest.permission.CAMERA},220);show("Flashlight","Camera permission is only used for the flashlight. Grant permission, then choose Pulse again.");return;}
        if(activeTorch!=null)return;
        try{camera=(CameraManager)activity.getSystemService(Context.CAMERA_SERVICE);for(String id:camera.getCameraIdList()){if(Boolean.TRUE.equals(camera.getCameraCharacteristics(id).get(CameraCharacteristics.FLASH_INFO_AVAILABLE))){camera.setTorchMode(id,true);activeTorch=id;handler.postDelayed(this::stopTorch,650);return;}}show("Flashlight","No flash available.");}catch(Exception e){stopTorch();show("Flashlight","Unavailable or in use.");}
    }
    void stopTorch(){handler.removeCallbacksAndMessages(null);if(activeTorch!=null){try{camera.setTorchMode(activeTorch,false);activeTorch=null;}catch(Exception e){Toast.makeText(activity,"Flashlight off request failed; turn it off manually",Toast.LENGTH_LONG).show();}}}
}
