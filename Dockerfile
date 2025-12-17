# Start from an Ubuntu-based image with mamba
FROM mambaorg/micromamba

USER root

# Install dependencies
RUN apt-get update && apt-get full-upgrade
RUN apt-get install --no-install-recommends -y gnuplot apache2 cron
# Remove apt temp files to save space
RUN rm -fr /var/lib/apt/lists/*

# Schedule the script to run every 5 minutes during work hours
RUN echo "*/5 8-17 * * 1-5 /home/mambauser/ETOH/bash_script/ETOH_microphone_temp_humid_vapor_shell.txt" | crontab -

USER $MAMBA_USER

COPY ETOH /home/mambauser/ETOH
COPY html /var/www/html

# Set up mamba environment
RUN micromamba create -n etoh && \
micromamba install -y -n etoh -c conda-forge pyserial && \
micromamba clean -a -y
ENV ENV_NAME=etoh

USER root
CMD ["apachectl", "-D", "FOREGROUND"]
