# Magical Tours on AWS

A hands-on cloud project: deploying and operating a real website on AWS.

The website itself lives in [Magical-Tours](https://github.com/Karirih/Magical-Tours),
a multi-page HTML/CSS tourism website I built in Year 1 of my BSc Computing.
This repository is the cloud side: how it is hosted, delivered, made
interactive and monitored on AWS.

## What I am building, step by step
1. **Amazon S3** — static website hosting for the site files
2. **Amazon CloudFront** — HTTPS and fast global delivery
3. **Serverless contact form** — API Gateway + Lambda + DynamoDB,
   so visitors can send enquiries that are stored safely
4. **Amazon CloudWatch** — monitoring, logs and alerts,
   like a real operations team
5. **Documentation** — architecture diagram, deployment steps,
   what broke and how I fixed it

## Status
- [x] Step 1: S3 hosting — bucket `magical-tours-karirih`, Europe (Stockholm) eu-north-1, 9 site files uploaded
- [x] Step 2: CloudFront + HTTPS — live at https://d2fxyjw0eeejiq.cloudfront.net/ (default root object `index.html`, North America and Europe price class, no WAF). The S3 bucket is now private: Block Public Access is on, the old public-read policy was removed, static website hosting is disabled, and only my CloudFront distribution can read the bucket through Origin Access Control. I also set a zero-spend budget alert first, because protecting cost is part of cloud engineering.
- [x] Step 3: Serverless contact form — DynamoDB table `magical-tours-enquiries` (provisioned 5 read / 5 write, inside the always-free allowance, deletion protection on), Python Lambda `magical-tours-contact` (code in `lambda_function.py`) with a least-privilege role that can only write to this one table, and HTTP API `magical-tours-api` (POST /contact, CORS allowing only my CloudFront site). The live contact page sends enquiries through API Gateway to Lambda, which stores them in DynamoDB — proved end to end on 26 Dec 2026 with a real enquiry from the website. MFA is enabled on my AWS Builder ID.
- [ ] Step 4: CloudWatch monitoring and alerts
- [ ] Architecture diagram and lessons learned

## About me
Final-year BSc Computing student (diploma in IT), based in
Königs Wusterhausen near Berlin. Aspiring Cloud Engineer, AWS Associate
certification in progress, CCNA in progress, German A2 working toward B1.
Building cloud projects consistently and publishing them here.
