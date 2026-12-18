You can read this piece on [Substack](https://kindatechtalk.substack.com/p/api-explained-but-i-respect-your?r=9cjvdt&utm_campaign=post-expanded-share&utm_medium=web).

# API explained (but I respect your time)

What you need (both are free):
- [Open-Meteo API](https://open-meteo.com/)
- [Postman](https://www.postman.com/)
- Python, for the last step

## Get data from API

Think of an API as a mailman between you and a server (a server is just a computer that stores the data you want). You hand the mailman a request, he delivers it, and he brings back the answer.

Now let's see it in practice.

We’ll use the Open-Meteo API because it’s free and doesn’t need a key.

The Open-Meteo docs give us this link:

```
https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m
```

Open it, and you'll see a wall of text that looks messy and scary.

![JSON response in browser](imgs/browser-response.png)

But it’s actually easy to read. Every piece of data follows the same pattern:
```
{
	"Key": value
}
```

The key is the "name" of the data, and the value is the data itself. For example:

![JSON key-value pair example](imgs/json-example.png)

Raw JSON is not pretty enough, so I prefer Postman. It’s a free tool for sending requests and reading responses. This is the same response there:

![Response in Postman](imgs/postman-response.png)

Much better, right?

Now look at the link again. Everything after the ? is a list of *query parameters*, like `latitude=52.52` and `hourly=temperature_2m`. These are the settings you send with your request to say exactly what you want from the API. The keys in the response (*latitude*, *generationtime_ms*, and so on) are the answer; the query parameters are your question. Change them - and you get different data.

In Postman, you don’t have to edit the link by hand, just fill in the *Query Params table*. Let’s say we want the forecast for San Francisco for the next 3 days. The params will look like this:

![Query Params Table in Postman](imgs/query-params-table.png)

`forecast_days` is set for 3 because we want a forecast for 3 days, and daily asks for the mean temperature 2 meters above the ground for each of those days. The dates come along automatically.

And here's the response:
![Postman Response with the Weather Forecast in SF for 3 Days](imgs/postman-sf-response.png)

If you want to play around more, the [Open-Meteo docs](https://open-meteo.com/en/docs) list everything you can ask for.

## Access data with Python
Now let’s get a piece of data out of this. To keep it simple, I’ll copy-paste the response into a Python variable called `openmeteo_response`. (In a real project your code would send the request itself, but that’s a topic for another day.)

![OpenMeteo Response Variable in Python](imgs/response-var.png)

An API returns JSON, and in Python it works like a dictionary. To get a value, put its key in square brackets:

```
Object["key"]
```
So to get our forecast, we use `openmeteo_response["daily"]`.

The result, forecast_data, is just another JSON object. The dates are in one list, and the temperatures are in another.

![Forecast Python Variable Printed](imgs/forecast-var-printed.png)


Say we want the temperature for December 15. Lists start counting from 0, so December 14 is [0] and December 15 is [1]:

```
forecast_data["temperature_2m_mean"][1]
````

This gives us `11.6`, the mean temperature in °C.

That’s the whole idea. You send a request with query params, get JSON back, and pick out what you need with keys and indexes. Most web APIs work like this, just with different data.