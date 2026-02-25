from fastapi import FastAPI


version = "1"

app = FastAPI(
    title="Ecommerce",
    description="This is an ecommerce practice platform",
    version=version
)

