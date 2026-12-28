from fasthtml.common import *
import edge_tts
import asyncio


app,rt=fast_app(live=True)
voices=asyncio.run(edge_tts.list_voices())[:5]
print(voices)
def sidebar():
    return Div(
       
        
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