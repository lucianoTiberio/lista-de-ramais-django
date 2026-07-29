#Esse arquivo é responsavel por iniciar a gravação dos logs
#Ele deve ser chamado no arquivo MAIN(principal), deve ser o primeiro importe
#import log.py
#os arquivos que vão utilizar o logging para registrar
#devem esta com
# import logging
#logger = logging.getLogger(__name__)
#para funcionar

import logging
import os
import time
from datetime import date

data_arquivo = date.today().strftime('%Y-%m-%d')

#função para limpas os logs com mais de 30 dias
def limpar_logs_antigos(pasta_logs = 'app_listaderamais/log', dias_limite=30):
    agora = time.time()  # timestamp atual
    limite_segundos = dias_limite * 24 * 60 * 60  # 30 dias convertidos para segundos

    for nome_arquivo in os.listdir(pasta_logs):
        caminho_completo = os.path.join(pasta_logs, nome_arquivo)

        if os.path.isfile(caminho_completo):
            data_modificacao = os.path.getmtime(caminho_completo)
            idade_arquivo = agora - data_modificacao

            if idade_arquivo > limite_segundos:
                os.remove(caminho_completo)
                print(f"[LOG CLEANUP] Arquivo removido: {nome_arquivo}")

limpar_logs_antigos()

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'app_listaderamais/log/app_{data_arquivo}.log'),
        logging.StreamHandler()
    ]
)

