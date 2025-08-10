import aiohttp
import logging

async def get_cat_photo():
    try:
        base_url = "https://api.thecatapi.com/v1/images/search"
        async with aiohttp.ClientSession() as session:
            async with session.get(base_url) as resp:
                data = await resp.json()
                image_url = data[0]['url']
                return image_url
    except Exception as e:
        logging.error(e)
        return None
