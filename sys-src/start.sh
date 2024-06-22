# 0 = true, 1 = false
pipeline=1
while getopts ":p" opt;
do
    case $opt in
        p)
            pipeline=0
            ;;
        \?)
            echo "Only valid flag is '-p' for use in the CI/CD pipeline"
            exit 1
            ;;
    esac
done

volumes=( SvelteOutput UserData pix2pixModelData )
for volume in "${volumes[@]}";
do
    if [[ ! -z $(docker volume ls | grep -w ${volume}) ]]; then
        echo "Volume ${volume} already exists"
    else
        echo "Create volume ${volume}, because it doesn't exist yet."
        docker volume create ${volume}
    fi
done

download_url="https://www.cs.cmu.edu/~img2img-turbo/models/sketch_to_image_stochastic_lora.pkl"
download_folder="Backend2/checkpoints"
download_file="${download_folder}/sketch_to_image_stochastic_lora.pkl"

# Check if the download folder exists
if [[ -d "${download_folder}" ]]; then
    echo "Download folder ${download_folder} already exists."
else
    echo "Creating download folder ${download_folder}."
    mkdir -p "${download_folder}"
fi

# Check if the file already exists in the download folder
if [[ -f "${download_file}" ]]; then
    echo "File ${download_file} already exists. Skipping download."
else
    echo "Downloading ${download_url} to ${download_file}."
    curl -o "${download_file}" "${download_url}"
fi

if [[ ${pipeline} -eq 1 ]]; then
    docker-compose -f compose.yaml up
else
    docker-compose -f compose.cloud.yaml build
fi