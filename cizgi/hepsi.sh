i(){ python3 yap.py $1 v $1_a.mp4 0 $(($2/2)) & python3 yap.py $1 v $1_b.mp4 $(($2/2)) $2 & wait
printf "file $1_a.mp4\nfile $1_b.mp4\n" > $1.txt
ffmpeg -y -loglevel error -f concat -i $1.txt -i $1.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$3"; }
O=/mnt/user-data/outputs
i "$1" $2 "$3"
