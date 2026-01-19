from django.shortcuts import render
from django.http import HttpResponse;

# Create your views here.
def display(request):
    print("Welcome/ url is requested  & display() is executed");
    ss = '''
            <center>
               <h2 style="color:Brown;">
                   Hello User, Welcome to Django First-Project
                   First-App views.py display()..!!
               </h2>
               <hr />
            </center>
         ''';
    
    resp = HttpResponse(ss)
    return resp;


def show(request):
    ss = '''
         <!--
    HTML Webpage to display "welcome-message" with different headings
	(c:\vijay\HTML\Welcome.html)
-->

<html>
    <head>
	    <title>**Welcome-page**</title>
		<style>
		    h1{
			    color:blue;
			}
			h2{
			    color:green;
			}
			h3{
			    color:orange;
			}
			h4{
			    color:yellow;
			}
			h5{
			    color:pink;
			}
			h6{
			    color:brown;
			h1,h3,h5{
			    background-color:yellow;
			}
			h2,h4,h6{
			    background-color:lightgreen;
			}
		</style>
	</head>
	 
	 
	<body>
	    <center>
		<h1>**Welcome to DJANGO HTML Webpage**</h1>
        <hr color="brown" width="95%" />
	    <h2>**Welcome to DJANGO HTML Webpage**</h2>
		<hr  color="brown" width="85%" />
		<h3>**Welcome to DJANGO HTML Webpage**</h3>
		<hr color="brown" width="75%" /> 
		<h4>**Welcome to DJANGO HTML Webpage**</h4>
		<hr color="brown" width="65%" /> 
		<h5>**Welcome to DJANGO HTML Webpage**</h5>
		<hr color="brown" width="55%" /> 
		<h6>**Welcome to DJANGO HTML Webpage**</h6>
		<hr color="brown" width="45%" />
		</center>
	</body>
</html>
    '''
    return HttpResponse(ss)



def hello(request):
    print("hello/ url is required & hello() is executed");
    ss='''
    <html>
        <head>
           <title>Hello Webpage</title>
           <style>
               h1{
                   color:Blue;
                   width:90%
               }
               h2{
                   color:Green;
                   width:80%
               }
               h3{
                   color:Red;
                   width:70%
               }
               h1,h2,h3{
                  background-color:lightgreen;
                  border:2px Solid Brown;
               }
           </style>
        </head>  
        <body>
            <center>
                <h1>Hello User..!!</h1>
                <hr color='brown' width='80%'/>
                <h2>Welcome to Django-App</h2>
                <hr color='brown width='60%'/>
                <h3>Have a nice day..</h3>
                <hr color='brown' width='40%'/>
            </center>
        </body>
    </html>
    ''';
    return HttpResponse(ss);



import time;
def senddatetime(request):
    print("dtime/ url is requested & senddatetime() is executed");
    ct = time.ctime()
    print("Client request Date & time on server :: ",ct);
    ss='''
    <html>
        <head>
            <title>Date-time Webpage</title>
            <style>
                h1{
                    color:Blue;
                    width=90%;
                }
                h2{
                    color:Green;
                    width=80%;
                }
                h3{
                    color:Red;
                    width=70%;
                }
                h1,h2,h3{
                  background-color:lightgreen;
                  border:2px Solid Brown;
               }
            </style>
        </head>
        <body>
            <center>
                <h1>Welcome to DJANGO-USER..!!</h1>
                <hr color='brown' width='80%'/>
                <h2>Server-Date & time :: </h2>
                <hr color='brown' width='70%'/>
                <h3>''',ct,'''</h3>
                <hr color='brown' width='60%'/>
            </center>
        </body>
    </html>
    ''';
    return HttpResponse(ss);


def demo(request):
    print("multiple-Requests-URLs same response");
    htmldata='''<center>
        <h1>Welcome Demo User!!!<h1/>
        <hr />
        <h2>This is Same-Output for diff-multiple-Requests-URLs<h2/>
        <hr />
        <h3>Have a Great day...</h3>
        <hr />
        </center>''';
    return HttpResponse(htmldata);



def homepage(request):
    print("multiple-Requests-URLs same response");
    htmldata='''<center>
        <h1>Welcome to DEFAULT Home page!!!<h1/>
        <hr />
        <h2>Your Request page is NOT-Found...<h2/>
        <hr />
        <h3>Plz try other URL or links!!!</h3>
        <hr />
        </center>''';
    return HttpResponse(htmldata);