package com.example.sirius;

import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
import android.view.Gravity;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        TextView greeting = new TextView(this);
        greeting.setText("Привет! Я Sirius. Начинаю работу");
        greeting.setTextSize(22);
        greeting.setGravity(Gravity.CENTER);
        setContentView(greeting);
    }
}
