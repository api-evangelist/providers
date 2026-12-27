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
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://endoquestrobotics.com/
- group: other
  title: ''
  type: Product
  url: https://endoquestrobotics.com/next-generation-robotic-surgery/
- group: company
  title: ''
  type: Blog
  url: https://endoquestrobotics.com/latest-news/
- group: operate
  title: ''
  type: PressReleases
  url: https://endoquestrobotics.com/media/
- group: company
  title: ''
  type: Careers
  url: https://endoquestrobotics.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://endoquestrobotics.com/contact/
- group: other
  title: ''
  type: Patents
  url: https://endoquestrobotics.com/patent-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://endoquestrobotics.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endoquestrobotics.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/endoquest
- group: company
  title: ''
  type: Twitter
  url: https://x.com/endoquestrobot
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/endoquest-robotics_stock/
- group: auth
  href: https://artifacts.apis.io/endoquest-robotics/security/endoquest-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endoquest-robotics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/endoquest-robotics/terms/endoquest-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/endoquest-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/endoquest-robotics/privacy/endoquest-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/endoquest-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/endoquest-robotics/eligibility/endoquest-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/endoquest-robotics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/endoquest-robotics/data-license/endoquest-robotics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/endoquest-robotics-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: EndoQuest Robotics manufactures a pre-commercial surgical robot — console, patient cart and 6mm flexible instruments — whose control software is embedded in the device and never exposed, and endoquestrobotics.com is a nine-page marketing site whose own sitemap.xml lists only home, contact, news, product, media, careers, patents, terms and privacy, with no /developers, no /api, no GitHub organization, and no api./docs./ developer. subdomain resolving in DNS.
  evidence:
  - status: 200
    url: https://endoquestrobotics.com/sitemap.xml
  - status: 404
    url: https://endoquestrobotics.com/developers
  - status: 404
    url: https://endoquestrobotics.com/openapi.json
  - status: 404
    url: https://endoquestrobotics.com/llms.txt
  - status: 404
    url: https://endoquestrobotics.com/.well-known/agent-card.json
  - status: 404
    url: https://endoquestrobotics.com/.well-known/agent.json
  - status: 404
    url: https://api.github.com/orgs/endoquestrobotics
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'EndoQuest Robotics is a Houston, Texas medical device company — founded in 2017 and operating as ColubrisMX until its June 2022 rebrand — developing what it calls the world''s first flexible endoluminal robotic surgical system. Its Endoluminal Surgical (ELS) System pairs an ergonomic physician console (high-definition monitor, hand controllers, foot pedals) with a mobile patient cart and positioning arm, driving two 6mm flexible robotic instruments and a 3.7mm high-definition robotic camera through the EndoDrive, with up to seven degrees of freedom and additional channels for insufflation, suction, irrigation and third-party accessories. The design targets scar-free minimally invasive procedures inside the gastrointestinal tract — including appendectomy and cholecystectomy — performed through natural orifices or a single transumbilical incision. The company was accepted into the FDA''s Safer Technologies Program in December 2023, received an investigational device exemption
  in December 2024, and began first colorectal cases in its PARADIGM pivotal multicenter study in May 2025. The system is not FDA-cleared and is not for commercial sale. EndoQuest sells surgical robotics hardware, not software: it publishes no API, developer portal, SDK, or machine-readable contract of any kind, and its nine-page marketing site carries no developer surface.'
image: https://endoquestrobotics.com/images/logo-header.svg
layout: provider
modified: '2026-08-12'
name: EndoQuest Robotics
nav: Providers
network: true
overview: 'EndoQuest Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Surgical Robotics, Robotics, and Endoluminal Surgery.


  EndoQuest Robotics'' developer surface includes engineering blog and 16 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/endoquest-robotics/endoquest-robotics-2026-09-02T145357.png
security:
- kind: domain-security
  name: EndoQuest Robotics Domain Security
  slug: endoquest-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: endoquest-robotics
tags:
- Company
- Medical Devices
- Surgical Robotics
- Robotics
- Endoluminal Surgery
- Gastroenterology
- Minimally Invasive Surgery
- Healthcare
- Medical Technology
- Deep Tech
- Texas
website: https://endoquestrobotics.com/
---
