from pygame import*
import sounddevice as sd
import scipy.io.wavfile as wav

#Налаштування звуку
fs = 44100
recording = None
is_recording = False
voice_file = 'voice_record.waw'
minus_track = 'SmaragdoveNebo.mp3'


init()
mixer.music.set_volume(0.5)
window_size = (600,400)
window = display.set_mode(window_size)
clock = time.Clock()
font.init()
font_big = font.SysFont('Arial',32)
btn_rect = Rect(200,150,200,80)
rect_color = 'white'
btn_text = 'Запис'
play = True

seconds = 180

def start_voice_record():
    global recording
    recording = sd.rec(int(seconds * fs), samplerate=fs,channels=1,dtype='int16')

def stop_voice_record():
    global recording
    sd.stop()
    if recording is not None:
        wav.write(voice_file,fs,recording)

def play_song_and_voice_together():
    mixer.music.load(minus_track)
    mixer.music.play()
    voice_sound = mixer.Sound(voice_file)
    voice_sound.play()

while play:
    for e in event.get():
        if e.type == QUIT:
            play = False
        if e.type == MOUSEBUTTONDOWN:
            if btn_rect.collidepoint(e.pos):
                if not is_recording:
                    rect_color = 'red'
                    btn_text = 'Стоп та прослухати'
                    is_recording = True
                    mixer.music.load(minus_track)
                    mixer.music.play()
                    start_voice_record()
                else:
                    rect_color = 'white'
                    btn_text = 'Запис'
                    stop_voice_record()
                    play_song_and_voice_together()

    window.fill('grey')
    draw.rect(window,rect_color,btn_rect)
    text_surface = font_big.render(btn_text,True,'black')
    window.blit(text_surface,(btn_rect.x + 20, btn_rect.y +20))

    display.update()
    clock.tick(60)



