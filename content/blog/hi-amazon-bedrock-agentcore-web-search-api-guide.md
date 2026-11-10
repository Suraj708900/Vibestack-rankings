title: Amazon Bedrock AgentCore Web Search API: कोड से InvokeWebSearch चलाएँ, फ़िल्टर, लागत और रीजन
keyword: agentcore web search api
secondary: invokewebsearch, amazon bedrock agentcore वेब सर्च
intent: informational
cluster: AI agents
pillar: /blog/how-to-build-an-ai-agent.html
description: AWS ने AgentCore Web Search API को generally available किया। boto3 से InvokeWebSearch कैसे चलाएँ, डोमेन और तारीख़ फ़िल्टर, $7 प्रति 1,000 क्वेरी कीमत और रीजन।
category: agents
cover: us-EDZTb2SQ6j0
cover_alt: लैपटॉप पर टाइप करता व्यक्ति, जो कोड से Amazon Bedrock AgentCore Web Search API चलाते डेवलपर को दर्शाता है
cover_credit: Photo by Benjamin Dada on Unsplash
cover_source: https://unsplash.com/photos/person-typing-on-gray-and-black-hp-laptop-EDZTb2SQ6j0?utm_source=aiuseflow&utm_medium=referral
cover_license: Unsplash License (free to use) https://unsplash.com/license
seo_title: AgentCore Web Search API: InvokeWebSearch गाइड और लागत
seo_description: AWS का AgentCore Web Search API अब generally available है। boto3 से InvokeWebSearch चलाएँ, डोमेन और तारीख़ फ़िल्टर लगाएँ, और $7 प्रति 1,000 क्वेरी का बजट बनाएँ।
schema_type: Article
date: 2026-11-10
author: Suraj Kumar
---
*Also available in English: [Read this article in English](/blog/amazon-bedrock-agentcore-web-search-api-guide.html)*

**10 नवंबर 2026 को AWS ने Amazon Bedrock AgentCore पर Web Search API को generally available किया। Web Search पहले से AgentCore Gateway के ज़रिए MCP टूल के रूप में मिलता था; नया InvokeWebSearch API एक कॉल में, बिना कोई resource बनाए, सर्च नतीजे सीधे आपके कोड को देता है।** इससे यह उन ऐप, custom agent loops और batch डेटा जॉब के लिए काम का है जिन्हें बस ताज़ा वेब नतीजे चाहिए। जानिए इसे कैसे चलाएँ, फ़िल्टर क्या करते हैं और इसकी लागत क्या है।

## API या Gateway: कौन-सा इस्तेमाल करें

![AgentCore Web Search API और Gateway MCP connector की तुलना](/img/blog/agentcore-web-search-api-vs-gateway.svg)
*AWS की घोषणा और Classmethod के docs सार पर आधारित। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

Classmethod के सार के अनुसार docs का नियम सीधा है: नतीजे कोड में चाहिए तो API, और एजेंट को MCP टूल के रूप में सर्च चलाना है तो Gateway connector। API को AWS SDK या CLI से चलाया जाता है और IAM से अधिकृत किया जाता है, जबकि Gateway JWT भी सपोर्ट करता है। संख्या न देने पर API 25 तक नतीजे देता है, Gateway 10 तक।

## एक छोटा कॉल

Classmethod के टेस्ट में boto3 का `bedrock-agentcore` क्लाइंट (boto3 1.43.127 या नया) इस्तेमाल हुआ और `bedrock-agentcore:InvokeWebSearch` IAM अनुमति ज़रूरी थी:

```python
import boto3
client = boto3.client("bedrock-agentcore", region_name="ap-northeast-1")
r = client.invoke_web_search(webSearchId="web-search.v1",
                             searchQuery="AgentCore Web Search", maxResults=5)
for x in r["results"]:
    print(x.get("title"), x.get("url"), x.get("publishedAt"))
```

- `searchQuery` 200 अक्षरों तक हो सकता है; `maxResults` 1 से 25 तक।
- `filters.domainFilter` में शामिल और बाहर करने के लिए 100-100 डोमेन तक दे सकते हैं।
- `filters.publishedDateFilter` पब्लिश होने के समय से नतीजे सीमित करता है।

हर नतीजे में टेक्स्ट अंश हमेशा होता है; AWS के अनुसार टाइटल, URL और पब्लिश समय उपलब्ध होने पर ही आते हैं, इसलिए उन्हें `.get()` से पढ़ें। Classmethod को Tokyo में 0.49 सेकंड में तीन नतीजे मिले, और डिफ़ॉल्ट सर्च में 20 नतीजे आए जिनका कुल टेक्स्ट लगभग 12,000 अक्षर था, जो LLM को देने के लिए बहुत है। `maxResults` कम रखें। उनके फ़िल्टर वाले टेस्ट में कई नतीजे टैग और लेखक पेज थे, इसलिए अपनी क्वेरी पर गुणवत्ता जाँचें।

## लागत और रीजन

![AgentCore Web Search API की लागत: $0.007 प्रति क्वेरी, $7 प्रति 1,000, $70 प्रति 10,000](/img/blog/agentcore-web-search-cost.svg)
*AWS की $7 प्रति 1,000 क्वेरी कीमत पर हमारा हिसाब। यह इलस्ट्रेशन है, स्क्रीनशॉट नहीं।*

AWS $7 प्रति 1,000 क्वेरी लेता है, जो Gateway जितना ही है, और कोई gateway शुल्क नहीं। हमारे हिसाब से यह $0.007 प्रति क्वेरी, या 10,000 क्वेरी के लिए $70 है। इसे VPC से AWS PrivateLink के ज़रिए चला सकते हैं और रिक्वेस्ट को CloudTrail data events के रूप में लॉग कर सकते हैं। लॉन्च पर रीजन हैं US East (N. Virginia और Ohio), US West (Oregon), Asia Pacific (Sydney और Tokyo) और Europe (Ireland)। Mumbai सूची में नहीं है, इसलिए भारतीय टीमें Tokyo या Sydney की अतिरिक्त latency का ध्यान रखें।

पृष्ठभूमि के लिए [AI एजेंट कैसे बनाएँ](/blog/how-to-build-an-ai-agent.html), हमारा [MCP explainer](/blog/mcp-explained.html) और [AWS Infinity AI agent runtime](/blog/aws-infinity-ai-agent-runtime.html) पर रिपोर्ट पढ़ें।

## स्रोत

- [Amazon Bedrock AgentCore now offers a Web Search API, AWS What's New (10 Nov 2026)](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-bedrock-agentcore-web-search-api/)
- [Amazon Bedrock AgentCore Web Search API has been released, DevelopersIO by Classmethod (10 Nov 2026)](https://dev.classmethod.jp/en/articles/bedrock-agentcore-web-search-api/)

## FAQ

### क्या अब वेब सर्च के लिए AgentCore Gateway चाहिए?
नहीं। InvokeWebSearch सीधा API है, कोई resource नहीं बनाना पड़ता। एजेंट को MCP टूल के रूप में सर्च चलाना हो तो Gateway अब भी विकल्प है।

### AgentCore Web Search API की कीमत क्या है?
AWS $7 प्रति 1,000 क्वेरी बताता है, बिना gateway शुल्क के।

### क्या यह Mumbai में उपलब्ध है?
नहीं। लॉन्च रीजन N. Virginia, Ohio, Oregon, Sydney, Tokyo और Ireland हैं।

### एक कॉल में कितने नतीजे मिल सकते हैं?
1 से 25 तक, maxResults से तय करें।
