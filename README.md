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
- [x] Step 1: S3 static hosting — live at http://magical-tours-karirih.s3-website.eu-north-1.amazonaws.com (bucket `magical-tours-karirih`, Europe (Stockholm) eu-north-1, public-read bucket policy, index/error document `index.html`)
- [ ] Step 2: CloudFront + HTTPS
- [ ] Step 3: Serverless contact form
- [ ] Step 4: CloudWatch monitoring and alerts
- [ ] Architecture diagram and lessons learned

## About me
Final-year BSc Computing student,Diploma in IT, based in
Königs Wusterhausen near Berlin. Aspiring Cloud Engineer, AWS Certified Solutions Architect Associate in progress, CCNA certified, German A2 working toward B1.
Building cloud projects consistently and publishing them here.
