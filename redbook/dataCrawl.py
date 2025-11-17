# -*- coding: UTF-8 -*-
import time
import os
import random
import queue
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

class XhsCrawler:
    def __init__(self):
        self.imageList = [
            "https://www.xiaohongshu.com/explore/6902d8c300000000040231a4?xsec_token=ABTbt42RRe9hohwYvxiNppFjiFkBZP-QvswQR70ax2f14=&xsec_source=pc_feed"
        ]
        
        self.videoList = [
            "https://www.xiaohongshu.com/explore/6905c672000000000401761b?xsec_token=ABFDBB8lAy5fRWVjQoN4WUuw0jFPJtH0UMasvAyvsuhO8=&xsec_source=pc_feed"
        ]
        
        self.browsers = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        ]


    def save_data(self, category, subcategory, data):
        pass


    def block_redirects(self, page):
        pass
        # 1. 阻止 HTTP 重定向（301/302 等状态码）
        # def handle_route(route):
        #     # 检查响应是否为跳转状态码
        #     if route.request.redirected_from or (300 <= route.request.response().status <= 399):
        #         route.abort()  # 终止跳转请求
        #     else:
        #         route.continue_()  # 正常加载其他请求

        # page.route("**/*", handle_route)  # 拦截所有请求

        # 2. 阻止页面内 JS 跳转（覆盖 location 和 history 方法）
        # page.add_init_script("""
        #     // 禁止 location 跳转
        #     Object.defineProperty(window, 'location', {
        #         set: function() {},  // 禁止赋值（如 location.href = 'xxx'）
        #         writable: false
        #     });
        #     // 禁止 history 跳转
        #     window.history.pushState = function() {};
        #     window.history.replaceState = function() {};
        #     window.history.go = function() {};
        #     window.history.back = function() {};
        #     window.history.forward = function() {};
        # """)    

    def deal_image(self, browser, imgUrl):
        # 随机生成更真实的User-Agent
        user_agents = [
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.1 Safari/605.1.15",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        ]
        
        # 随机选择User-Agent
        user_agent = random.choice(user_agents)
        
        # 添加更多请求头
        page = browser.new_page(
            user_agent=user_agent,
            extra_http_headers={
                'accept': 'application/json, text/plain, */*',
                'accept-language': 'zh-CN,zh;q=0.9',
                'cache-control': 'no-cache',
                'origin': 'https://www.xiaohongshu.com',
                'pragma': 'no-cache',
                'priority': 'u=1, i',
                'referer': 'https://www.xiaohongshu.com/',
                'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"macOS"',
                'sec-fetch-dest': 'empty',
                'sec-fetch-mode': 'cors',
                'sec-fetch-site': 'same-site',
                'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
                'x-b3-traceid': '1ce7a175ca183fdf',
                'x-s': 'XYS_2UQhPsHCH0c1Pjh9HjIj2erjwjQhyoPTqBPT49pjHjIj2eHjwjQ+GnPW/MPjNsQhPUHCHfM1qAZAPebK8SkYa7b/GnGlpM4jzMmNLfEaN78gq/mS8BYg/pHh+p8TN9khnniha/QxPrI7a/zDGA482r8dz9u3/rkz2gZFpgzxq0W7G08HPBzEy7ko+e+wz9pF4gS7pn4iybc380YMpBY/20SFz0YE8bpQ8rb7pbzmpSLIaDYNnb+tGp8o+0Hl8DMeJdmALdkaaSmpGpcAJo8UaM+18b8yJB+kz/mtLDS3PrRHz0FRHjIj2ecjwjHjKc==',
                'x-s-common': '2UQAPsHCPUIjqArjwjHjNsQhPsHCH0rjNsQhPaHCH0c1Pjh9HjIj2eHjwjQ+GnPW/MPjNsQhPUHCHdYiqUMIGUM78nHjNsQh+sHCH0c1wec1+sHVHdWMH0ijP/SY+0+f+AqI+fpM47Qh4flT2okDP0b1yASVygQk47k7+f898BYUPgiAPeZIPer9+0LEPjHVHdW9H0ijHjIj2eqjwjHjNsQhwsHCHDDAwoQH8B4AyfRI8FS98g+Dpd4daLP3JFSb/BMsn0pSPM87nrldzSzQ2bPAGdb7zgQB8nph8emSy9E0cgk+zSS1qgzianYt8p+s/LzN4gzaa/+NqMS6qS4HLozoqfQnPbZEp98QyaRSp9P98pSl4oSzcgmca/P78nTTL08z/sVManD9q9z1J9p/8db8aob7JeQl4epsPrz6agW3Lr4ryaRApdz3agYDq7YM47HFqgzkanYMGLSbP9LA/bGIa/+nprSe+9LI4gzVPDbrJg+P4fprLFTALMm7+LSb4d+kpdzt/7b7wrQM498cqBzSpr8g/FSh+bzQygL9nSm7qSmM4epQ4flY/BQdqA+l4oYQ2BpAPp87arS34nMQyFSE8nkdqMD6pMzd8/4SL7bF8aRr+7+rG7mkqBpD8pSUzrEQcA8Szb87PDSb/d+/qgzVJfl/4LExpdzQ4fRSy7bFP9+y+7+nJAzdaLp/2LSiz/H3wLzpag8C2/zQwrRQynP7nSm7cLS9yLPFJURAzrlDqA8c4M8QcA4SL9c78niELAzQzg8APFSc/gzn4MpQynzAP7P6q7Yy/fpkpdzjGMpS8pSn49YQ4DMd2Dr78nzM478IJf4AL7b7GDShJozQ2bk/J7p7/94n47mAq0zi8pL68/8P4fprLo4Bag8dqAbUJ7PlzbkkanD7q9kjJ7PA87QBaLLI8/+c4o8QynQa/7b7/FRl4BYQ2BpA2bm7+FSicnpnLozianW6qMSl4b+oqg4EJpm7zrS9anTQPFSF+BboLAz8N9pk4gzxanSTqDSb/7+/pdzCcfRB/auE4fpxwpk9anSb/D4M4okU4gzVag898/+c4bpOqrTSpDSwqMzIzgSQzLkSy9c6q9Tc4o+1Lo4laL+t8p+c49SQyepSpDbM/rS9+np8JURSPbmFLFSea7+nqg4n+BRTqLSbGjRQyAmAPn+68pcI+np8n/mS8S87pDS3LD8QPFMG/b87JFS9GMHjNsQhwaHCN/r9PALAw/LI+jIj2erIH0iINsQhP/rjwjQ1J7QTGnIjKc==',
                'x-t': '1762744005205',
                'x-xray-traceid': 'cd35dd79133c5e5e891389aa0f76d8da',
                'cookie': 'a1=19a63f7706euwrxvlmxzd21nk9liriwzw6fvdhr1z30000166592; webId=8c3b236f0f004e041ff6067dcd4d12a7; gid=yj0KY4YyYqEyyj0KqiWW8KxFKd7EFCh16CufiyuJyITj1hq83F3Euf888yKK2jJ8jJijYWid; abRequestId=8c3b236f0f004e041ff6067dcd4d12a7; webBuild=4.84.4; web_session=040069b5fddb29111a1afeeb253b4b92fd5be2; xsecappid=xhs-pc-web; acw_tc=0a0b116417627439887332453eeb8a33d97f3119ef397dc0c3be2b940a8e27; websectiga=634d3ad75ffb42a2ade2c5e1705a73c845837578aeb31ba0e442d75c648da36a; sec_poison_id=490ed017-fa6f-4d59-9d26-d41d578c5829; loadts=1762743999912; unread={%22ub%22:%22690c86fc000000000700c38f%22%2C%22ue%22:%22690ee62f0000000004005d20%22%2C%22uc%22:24}; RT="z=1&dm=xiaohongshu.com&si=b618b33a-8b6a-4186-b6fe-824e1739eba4&ss=mhsk95qh&sl=2&tt=2wu&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&nu=fahxp5vz&cl=h1c"',
            }
        )

        # 禁用自动化标识（核心反检测步骤）
        page.add_init_script("""
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            Object.defineProperty(navigator, 'languages', {get: () => ['zh-CN', 'zh']});
            Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3]});  # 模拟插件
        """)
        
        print(666)
        # 随机等待时间(3-10秒)
        time.sleep(random.uniform(3, 10))
        print(667)
        self.block_redirects(page)
        
        res = {}
        comment_response = None
        request_url = None
        # 拦截处理函数
        def handle_comment_route(route):
            print(701)
            nonlocal comment_response, request_url
            # 获取当前请求的完整URL
            request_url = route.request.url
            print(f"拦截到请求：{request_url}")
            
            # 继续发送请求并获取响应
            response = route.fetch()
            # 解析JSON响应（如果接口返回JSON）
            try:
                comment_response = response.json()
            except:
                # 若不是JSON，获取文本响应
                comment_response = response.text()
            
            # 将响应返回给页面，不影响页面正常加载
            print(comment_response)
            route.fulfill(response=response)
        
        page.route("**/api/sns/web/v2/comment/page**", handle_comment_route)
        print(669)
        
        # 随机等待后访问页面
        time.sleep(random.uniform(2, 5))
        page.goto(imgUrl, wait_until="domcontentloaded", timeout=60000)
        # 随机等待页面加载(30-90秒)
        time.sleep(random.uniform(5, 30))
        print(670)
        page.wait_for_timeout(10000)
        
        # page.locator("div.close-button").click()
        # page.wait_for_timeout(2000)
        
        img_locators = page.locator(".swiper-wrapper .swiper-slide .img-container img")
        print(img_locators)
        img_locators.wait_for()
        
        # 获取元素总数
        count = img_locators.count()
        print(f"共找到 {count} 张图片")
        
        # 提取所有 img 的 src 属性值
        img_urls = []
        for i in range(count):
            # 通过索引获取单个元素的 src 属性
            src = img_locators.nth(i).get_attribute("src")
            img_urls.append(src)      
            
        for url in img_urls:
            print(url)
            

        container = page.locator(".interaction-container .author-container .author-wrapper .info")
        container.wait_for(state="visible")
        user_icon = container.locator("a:first-child img").get_attribute("src")
        user_name = container.locator("a:nth-child(2) .username").text_content()
        
        container = page.locator(".interaction-container .note-scroller")
        container.wait_for(state="visible") 
        
        title = container.locator(".title").text_content().strip()
        desc_spans = container.locator(".desc .note-text span")
        desc_parts = [desc_spans.nth(i).text_content().strip() for i in range(desc_spans.count())]
        desc = "".join(desc_parts)
        
        tag_elements = container.locator(".desc .note-text .tag")
        tags = [tag_elements.nth(i).text_content().strip() for i in range(tag_elements.count())]
        
        date = container.locator(".bottom-container .date").text_content().strip()
        
        res["imgs"] = img_urls
        res["user_icon"] = user_icon
        res["user_name"] = user_name
        res["title"] = title
        res["desc"] = desc
        res["tags"] = tags
        res["date"] = date
        res["comment_response"] = comment_response
        
        print(res)
        
        browser.close()
        

    def run(self):
        # 检查路径是否存在
        if len(self.browsers) == 0:
            print("请在配置文件中至少添加一个浏览器类型")
            return
        
        for browser in self.browsers:
            if os.path.exists(browser):
                self.browser = browser

        if not self.browser:
            print("未找到浏览器程序，请确保配置正确")
            return
        print(f"开始处理小红书数据，当前浏览器为：{self.browser}")


        # 打开主页
        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path=self.browser,
                headless=False
            )
            
            for img in self.imageList:
                try:
                    self.deal_image(browser, img)
                except Exception as e:
                    print(e)
                
        

if __name__ == "__main__":
    crawl = XhsCrawler()
    crawl.run()
