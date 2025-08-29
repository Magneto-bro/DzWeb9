import scrapy
import json
import os

class AuthorsSpider(scrapy.Spider):
    name = "authors"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com"]

    def open_spider(self, spider):
       self.authors = []
       self.quotes = []

    def close_spider(self, spider):
        with open("authors.json", "w", encoding="utf-8") as f:
            json.dump(self.authors, f, ensure_ascii=False, indent=2)
        with open("quotes.json", "w", encoding="utf-8") as f:
            json.dump(self.quotes, f, ensure_ascii=False, indent=2)


    def parse(self, response):
        for quote in response.xpath("/html//div[@class='quote']"):
            items =  {
                "tags": quote.xpath("div[@class='tags']/a/text()").extract(),
                "author": quote.xpath("span/small/text()").get(),
                "quote": quote.xpath("span[@class='text']/text()").get()
            }

            self.quotes.append(items)

            author_link = quote.xpath("span/a/@href").get()
            if author_link:
                yield response.follow(author_link , self.parse_author)


        next_page = response.xpath("//li[@class='next']/a/@href").get()
        if next_page:
            yield response.follow(next_page, self.parse)

    def parse_author(self, response):
        item = {
            "fullname": response.xpath("//h3[@class='author-title']/text()").get().strip(),
            "born_date": response.xpath("//span[@class='author-born-date']/text()").get(),
            "born_location": response.xpath("//span[@class='author-born-location']/text()").get(),
            "description": " ".join(response.xpath("//div[@class='author-description']/text()").get().split())
        }
        self.authors.append(item)