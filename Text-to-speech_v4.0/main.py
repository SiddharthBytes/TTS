import os
from pathlib import Path
from fasthtml.common import *
import edge_tts
from concurrent.futures import ThreadPoolExecutor
import asyncio
import base64


BASE_DIR=Path(__file__).parent

app, rt= fast_app(static_path=BASE_DIR,
                  secret_key=os.getenv("SESSION_SECRET", "local-dev-only"),

                )


#lets group everything one by one
#if we will use pandas it will be done in a instant but we cant use pandas it will make the app size too much when deploying

 
voice_genderlist=[]#gender of voices
voice_rate='+0%'
voice_localename=[]#local name of voices

voice_displayname=[]#the display name of voices
#these were all what the user sees

#this is what system will reciev
voice_shortname=[]
#you may wonder how i have these much empty variables at top so the simple explaination is its v4 of TTS so 
# that not shocking 

voices=ThreadPoolExecutor().submit(asyncio.run,edge_tts.list_voices()).result()[:5]#i have taken help from claude to write this



for v in voices:
    gender=(v['Gender'])#get gender 
    voice_genderlist.append(gender)# add to list 
    races=(v['LocaleName'])#get locale name
    voice_localename.append(races)# add to list
    short=(v['ShortName'])#get short name
    voice_shortname.append(short)
#we will manually write the Displayname because it looks messy from friendlyname and from name
voice_displayname=['Adri','Willem','Anila','Ilir','Ameha']
#for adding this i opened a .ipynb file and used pandas to see data and wrote the name

submitted_voice=voice_shortname[0]#so by deafult use adri
def sidebar():
    return Div(H1("Voices Selection"),
               Label('Select a voice'),

               Form(Select(
                   Option(f'{voice_displayname[0]} | {voice_genderlist[0]} | {voice_localename[0]}',value=voice_shortname[0]),# 0,1,2,4,3 these are the top 5
                   Option(f'{voice_displayname[1]} | {voice_genderlist[1]} | {voice_localename[1]}',value=voice_shortname[1]),
                   Option(f'{voice_displayname[2]} | {voice_genderlist[2]} | {voice_localename[2]}',value=voice_shortname[2]),
                   Option(f'{voice_displayname[3]} | {voice_genderlist[3]} | {voice_localename[3]}',value=voice_shortname[3]),
                   Option(f'{voice_displayname[4]} | {voice_genderlist[4]} | {voice_localename[4]}',value=voice_shortname[4]),
                   Option('Nanami | Female | Japanese', value='ja-JP-NanamiNeural'),#i opened an ipynb file and get the japanese one 
                   Option('Aria | Female | English (US)', value='en-US-AriaNeural'),#and 2 english speakers that dont sound weird
                   Option('Guy | Male | English (US)', value='en-US-GuyNeural'),#i also got this two from that ipynb

                    name='voice'
                    ),
                hx_trigger='change' ,   
                hx_swap='innerHTML',#swap only innerhtml
                hx_target='#result',#target this id
                hx_post='/speak',#go to /speak
                ),Div(id='result'),#the id that is targeted
               
               
            
            style={
            'width': '200px',
            'min-height':'100vh',#vh is like 100%
            'padding': '20px',
            'color': '#ffffff',
            'background-image':"url('/static/bg4.webp')",
            'background-size':'100% 100%',
            'background-position':'center',
            'background-repeat':'no-repeat',
            'min-height':"100vh",
            'border-right': '5px solid #AE9FBB',})    


@rt('/speak')
async def get_speech(voice:str):
    global submitted_voice
    submitted_voice=voice
    print(submitted_voice)
    return ''# this return nothing actualy it returnsi string that is nothing

all_text=''

@rt('/voice')
async def speak(input:str):
    global all_text
    all_text=input
    print(input)

    communicate=edge_tts.Communicate(text=all_text,
                                     voice=submitted_voice,
                                     rate=voice_rate)

    audio_data=b''#bytesized string

    async for p in communicate.stream():
        if p['type']=='audio':
            audio_data+=p['data']
        else:
            pass
    audio=base64.b64encode(audio_data).decode('utf-8')

    return Audio(
        src=f'data:audio/mp3;base64,{audio}',
        controls=True,
        autoplay=True
    )

@rt('/')
def home():
    main_page=Div(
        H1(Span('Text',style={'color':"#22EB7695"}),Span('-To-',style={'color':"#B35959FF"}),Span('Speech',style={'color':"#49D68496"})),

                  Form(
                      Textarea(
                          name='input',
                          placeholder='please write what you want to hear.',
                          rows=6,
                          style={'width':'800px',
                                 'background-color':"#00000070",
                                 'color':"#FFFFFF"}
                      ),
                      Button('Click to Listen',type='submit'),
                      hx_swap='innerHTML',
                      hx_target='#voice',
                      hx_post='/voice'
                  ),Div(id='voice'),
        Form(Label('The slider controls Words Per Minute :'),
            Input(
                type='range',
                name='wpm',
                min=-50,
                max=50,
                value=0,
                step=5,
                style={'background-color':"#00FF886E",
                       'color':"#FFFFFF"}


            ),
            hx_trigger='change',
            hx_swap='none',
            hx_post='/update_slider'
                
        ),
        style={
               'min-height':"100vh"}
    
        )
    
    return Div(
        
        sidebar(),
        main_page,
        style={'background-image':"url('/static/bg2.jpg')",
               'background-size':'100% 100%',
               'background-position':'center',
               'background-repeat':'no-repeat',
               'min-height':"100vh",
               'display':'flex'}
    )
@rt('/update_slider')
async def update_slider(request):
    global voice_rate
    data= await request.form()
    wpm=int(data['wpm'])
    voice_rate=f'{wpm:+d}%'# this line add +wpm% so the edge tts can handle it
    return''

serve()