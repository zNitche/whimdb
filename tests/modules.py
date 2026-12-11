import multiprocessing
from whimdb import Server, Client


def server_worker(port):
    server = Server(port=port)
    server.start()


def get_server(port=8080):
    ctx = multiprocessing.get_context("spawn")

    process = ctx.Process(
        target=server_worker,
        args=(port,)
    )

    process.start()

    return process


def get_client(port=8080):
    return Client(database_id=0, addr="0.0.0.0", port=port)
