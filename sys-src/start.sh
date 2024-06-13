volumes=( SvelteOutput UserData )
for volume in "${volumes[@]}";
do
    if [[ ! -z $(docker volume ls | grep -w ${volume}) ]]; then
        echo "Volume ${volume} already exists"
    else
        echo "Create volume ${volume}, because it doesn't exist yet."
        docker volume create ${volume}
    fi
done

docker-compose -f compose.yaml up