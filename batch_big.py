from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("BatchBigData").getOrCreate()

url = "https://www.datos.gov.co/api/v3/views/gt2j-8ykr/query.csv?query=SELECT%20fecha_reporte_web,id_de_caso,departamento_nom,ciudad_municipio_nom,edad,sexo,estado"

df = spark.read.csv(url, header=True, inferSchema=True)

df.show(10)
df.printSchema()

df.groupBy("departamento_nom").count().show()
df.groupBy("sexo").count().show()
df.select(avg("edad")).show()