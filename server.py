from app.main import create_app
import uvicorn
import os
import socket

app = create_app()


def find_free_port(start_port: int = 8000, max_tries: int = 20) -> int:
	port = start_port
	for _ in range(max_tries):
		with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
			try:
				s.bind(("0.0.0.0", port))
				return port
			except OSError:
				port += 1
	raise RuntimeError(f"no free port found starting at {start_port}")


if __name__ == "__main__":
	# allow overriding via env
	requested = os.environ.get("PORT")
	try:
		start = int(requested) if requested else 8000
	except ValueError:
		start = 8000

	try:
		port = find_free_port(start_port=start, max_tries=50)
	except RuntimeError as e:
		print("ERROR: could not find free port:", e)
		raise

	print(f"Starting server on port {port} (requested {requested or 'default 8000'})")
	uvicorn.run(app, host="0.0.0.0", port=port)