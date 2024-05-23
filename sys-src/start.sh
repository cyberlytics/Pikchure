volume="SvelteOutput"
if [[ ! -z $(docker volume ls | grep -w ${volume}) ]]; then
    echo "Volume ${volume} already exists"
else
    echo "Create volume ${volume}, because it doesn't exist yet."
    docker volume create ${volume}
fi

docker-compose up