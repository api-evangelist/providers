---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/vlocity/security/vlocity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vlocity-domain-security.yml
- group: other
  href: https://artifacts.apis.io/vlocity/hosts/vlocity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vlocity-hosts.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  title: Domain Security Probe
  type: DomainSecurity
  url: https://raw.githubusercontent.com/api-evangelist/vlocity/refs/heads/main/security/vlocity-domain-security.yml
- group: other
  title: Salesforce (OmniStudio / Salesforce Industries)
  type: Successor
  url: https://apis.io/providers/salesforce/
coverage:
  checked: '2026-11-25'
  detail: Vlocity was absorbed into Salesforce OmniStudio in 2020; www.vlocity.com returns an Akamai edge error (403) and the bare vlocity.com times out, so no independent developer surface remains.
  evidence:
  - status: 403
    url: https://www.vlocity.com/
  - status: 0
    url: https://vlocity.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: Vlocity was an industry-cloud software company founded in 2014 (by David Schmaier and team) that built vertical CRM applications on the Salesforce Platform for communications, media, energy, insurance, health, and the public sector, along with the OmniStudio low-code toolset (OmniScript, FlexCards, DataRaptor, Integration Procedures). Backed by Bessemer Venture Partners, Accel, Sutter Hill Ventures, and Salesforce Ventures, Vlocity was acquired by Salesforce in 2020 and folded into Salesforce Industries; the platform now ships as Salesforce OmniStudio. Vlocity no longer exists as an independent company and publishes no independent developer portal or public API — its domain (vlocity.com) is defunct (HTTP 503) and is now operated by Salesforce (confirmed via SPF/DMARC delegation to salesforce.com and a Salesforce, Inc. TLS certificate). Any API surface lives under Salesforce OmniStudio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vlocity.png
layout: provider
modified: '2026-11-25'
name: Vlocity
nav: Providers
network: true
overview: Vlocity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, CRM, Industry Cloud, and Low-Code.
random_paper: 18
security:
- kind: domain-security
  name: Vlocity Domain Security
  slug: vlocity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vlocity
tags:
- Company
- Cloud
- CRM
- Industry Cloud
- Low-Code
- Salesforce
- Acquired
---
