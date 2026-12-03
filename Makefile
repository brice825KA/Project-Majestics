# Make File for Projects Majestics

src	=	$(wildcard src/*py main.py)

test	=	UniTest/*.py

bin	=	ApiMajestics

all:	$(bin)

$(bin):	api.sh
		./api.sh

exec:
		uvicorn myapi:app --reload

clean:
		rm -f $(bin)

re:	all