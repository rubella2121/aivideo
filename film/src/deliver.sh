set -e
export D=../output/episode-01
for mode in all credits;do
 name=The-Last-Verdict-E01
 if [ "$mode" = credits ];then name=$name-Clean;fi
 ffmpeg -nostdin -hide_banner -loglevel error -y -threads 2 -i cache/picture.mp4 -i cache/mix.wav -map 0:v -map 1:a -vf "scale=in_color_matrix=bt601:out_color_matrix=bt709,ass=cache/$mode.ass" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 3 -preset veryfast -crf 16.8 -maxrate 20M -bufsize 32M -g 48 -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -af "volume=0.5dB" -metadata title="The Last Verdict | 01 Let Me Stay Dead" -movflags +faststart -progress cache/$mode.log "$D/$name.mp4"
done
