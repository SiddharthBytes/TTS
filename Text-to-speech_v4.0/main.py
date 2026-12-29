from fasthtml.common import *
import edge_tts
import asyncio

#lets group everything one by one
#if we will use pandas it will be done in a instant but we cant use pandas it will make the app size too much when deploying

 
voice_genderlist=[]#gender of voices

voice_localename=[]#local name of voices

voice_displayname=[]#the display name of voices
#these were all what the user sees

#this is what system will reciev
voice_shortname=[]

voices= asyncio.run(edge_tts.list_voices())[:5]
app,rt=fast_app(live=True)


#not gonna repeat mistake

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


def sidebar():
    return Div(H1("Voices Selection"),
               Label('Select a voice'),

               Select(
                   Option(f'{voice_displayname[0]}|{voice_genderlist[0]}|{voice_localename[0]}',value=voice_shortname[0]),
                   Option(f'{voice_displayname[1]}|{voice_genderlist[1]}|{voice_localename[1]}',value=voice_shortname[1]),
                   Option(f'{voice_displayname[2]}|{voice_genderlist[2]}|{voice_localename[2]}',value=voice_shortname[2]),
                   Option(f'{voice_displayname[3]}|{voice_genderlist[3]}|{voice_localename[3]}',value=voice_shortname[3]),
                   Option(f'{voice_displayname[4]}|{voice_genderlist[4]}|{voice_localename[4]}',value=voice_shortname[4]),

               ),





        
        
        style={
            'width': '200px',
            'min-height': '100vh',
            'padding': '20px',
            'color': '#ffffff',
            'background-color': "#131353",
            })    

@rt('/')
def home():
    main_page=Div(H1(Span('Text',style={'color':"#49D68496"}),Span('-To-',style={'color':"#B35959FF"}),Span('Speech',style={'color':"#49D68496"})),
        style={'background-color':"#000000"}
    )
    return Div(
        
        sidebar(),
        main_page,
        style={'background-color':"#000000",
               'display':'flex'}
    )
serve()