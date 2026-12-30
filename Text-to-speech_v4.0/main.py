from fasthtml.common import *
import edge_tts
from concurrent.futures import ThreadPoolExecutor
import asyncio
#lets group everything one by one
#if we will use pandas it will be done in a instant but we cant use pandas it will make the app size too much when deploying

 
voice_genderlist=[]#gender of voices

voice_localename=[]#local name of voices

voice_displayname=[]#the display name of voices
#these were all what the user sees

#this is what system will reciev
voice_shortname=[]

voices=ThreadPoolExecutor().submit(asyncio.run,edge_tts.list_voices()).result()[:5]#i have taken help from claude to write this
#because i was facing error i was unable to solve even after trying alll approach

app,rt=fast_app()



for v in voices:
    gender=(v['Gender'])#get gender 
    voice_genderlist.append(gender)# add to list 
    races=(v['LocaleName'])#get locale name
    voice_localename.append(races)# add to list
    short=(v['ShortName'])#get short name
    voice_shortname.append(short)
#we will manually write the Displayname because it looks messy from friendlyname and from name
voice_displayname=['Adri','Willem','Anila','llir','Ameha']
#for adding this i opened a .ipynb file and used pandas to see data and wrote the name

submitted_voice=''
def sidebar():
    return Div(H1("Voices Selection"),
               Label('Select a voice'),

               Form(Select(
                   Option(f'{voice_displayname[0]} | {voice_genderlist[0]} | {voice_localename[0]}',value=voice_shortname[0]),
                   Option(f'{voice_displayname[1]} | {voice_genderlist[1]} | {voice_localename[1]}',value=voice_shortname[1]),
                   Option(f'{voice_displayname[2]} | {voice_genderlist[2]} | {voice_localename[2]}',value=voice_shortname[2]),
                   Option(f'{voice_displayname[3]} | {voice_genderlist[3]} | {voice_localename[3]}',value=voice_shortname[3]),
                   Option(f'{voice_displayname[4]} | {voice_genderlist[4]} | {voice_localename[4]}',value=voice_shortname[4]),

                    name='voice'
                    ),
                    Button('Click 2 Submit',type='submit'),
                    #submit button because unlike streamlit fasthtml doesnt automatically submit the result

                hx_swap='innerHTML',#swap only innerhtml
                hx_target='#result',#target this id
                hx_post='/speak',#go to /speak
                ),Div(id='result'),#the id that is targeted
               
               
            
            style={
            'width': '200px',
            'min-height': '100vh',#vh is like 100%
            'padding': '20px',
            'color': '#ffffff',
            'background-color': "#131353",
            })    


@rt('/speak')
async def get_speech(voice:str):
    global submitted_voice
    submitted_voice=voice
    print(submitted_voice)
    return ''# this return nothing actualy it returnsi string that is nothing
    

@rt('/')
def home():
    main_page=Div(H1(Span('Text',style={'color':"#49D68496"}),Span('-To-',style={'color':"#B35959FF"}),Span('Speech',style={'color':"#49D68496"})),

                  Form(
                      Textarea(
                          
                      )
                  ),
        style={'background-color':"#000000"},
    
        )
    
    return Div(
        
        sidebar(),
        main_page,
        style={'background-color':"#000000",
               'display':'flex'}
    )
serve()