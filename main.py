from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.audio import SoundLoader
from gtts import gTTS

class TTSApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        self.text_input = TextInput(hint_text="اكتب هنا النص...", font_size=20, size_hint=(1, 0.6))
        self.layout.add_widget(self.text_input)
        
        self.button = Button(text="حول لصوت", size_hint=(1, 0.2), font_size=24)
        self.button.bind(on_press=self.convert_text_to_speech)
        self.layout.add_widget(self.button)
        
        return self.layout

    def convert_text_to_speech(self, instance):
        text = self.text_input.text
        if text.strip():
            tts = gTTS(text=text, lang='ar')
            audio_file = "output.mp3"
            tts.save(audio_file)
            
            sound = SoundLoader.load(audio_file)
            if sound:
                sound.play()

if __name__ == "__main__":
    TTSApp().run()
