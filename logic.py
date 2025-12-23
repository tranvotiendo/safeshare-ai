import snowflake.snowpark as snowpark
from snowflake.snowpark.functions import col, avg

def main(session: snowpark.Session):
   
    df = session.table("ANALYTICS_VIEW")
    
 
    insight_df = df.group_by("REGION").agg(avg("REVENUE").alias("AVG_REVENUE"))
    
    return insight_df
