import re

text = """
Introduction to Big Data Technologies

Hive

Hive is a data warehouse system built on top of Hadoop.

It provides an SQL-like language called HiveQL.

Hive is commonly used for data analytics and batch processing.

Hive stores metadata in a metastore.

Hive queries are translated into execution jobs that run on a distributed cluster.

HBase

HBase is a NoSQL database that runs on Hadoop.

It provides random real-time read and write access to large datasets.

HBase stores data in tables, rows, and column families.

It is suitable for sparse datasets.

HBase is often used when low-latency access to large amounts of data is required.

MapReduce

MapReduce is a distributed programming model.

It consists of two major phases: Map and Reduce.

The Map phase processes input data and generates key-value pairs.

The Reduce phase aggregates intermediate results.

MapReduce is designed to process large datasets across many machines.
Spark

Spark is an in-memory distributed processing framework.

Spark is generally faster than MapReduce for iterative workloads.

Spark supports SQL, machine learning, graph processing, and streaming.

Spark applications can run on clusters of machines.

Spark keeps data in memory whenever possible to improve performance.

Comparison

Hive is mainly used for SQL-based analytics.

HBase is mainly used for low-latency data access.

MapReduce is a batch processing model.

Spark is a fast general-purpose data processing engine.

Special Fact

The blue elephant benchmark was completed in 17 minutes.

Additional Notes

Distributed systems divide work across multiple machines.

Fault tolerance allows systems to continue operating despite failures.

Scalability refers to the ability of a system to handle increasing workloads.

Data processing frameworks are often evaluated on speed, reliability, and scalability.
"""

sentences = re.split(r'(?<=[.!?])\s+', text)

#for s in sentences:
    #print(s)

print(type(sentences))

def make_chunks(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return sentences