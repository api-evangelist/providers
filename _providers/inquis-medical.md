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
- group: auth
  href: https://artifacts.apis.io/inquis-medical/security/inquis-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inquis-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inquismedical.com/
- group: company
  title: ''
  type: Blog
  url: https://inquismedical.com/about-us/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://inquismedical.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://inquismedical.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inquismedical.com/terms-and-conditions/
- group: operate
  title: ''
  type: FAQ
  url: https://inquismedical.com/faqs/
- group: company
  title: ''
  type: Careers
  url: https://inquismedical.com/careers/
- group: other
  title: ''
  type: Patents
  url: https://inquismedical.com/patents/
- group: other
  title: ''
  type: Technology
  url: https://inquismedical.com/technology/
- group: build
  title: ''
  type: ClinicalEvidence
  url: https://inquismedical.com/clinical-evidence/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InquisMedical
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inquis-medical/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Inquismedical
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@inquis.medical
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/inquis-medical_stock/
- group: agent
  href: https://artifacts.apis.io/inquis-medical/llms/inquis-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inquis-medical-llms.txt
- group: commercial
  href: https://artifacts.apis.io/inquis-medical/terms/inquis-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inquis-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inquis-medical/eligibility/inquis-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inquis-medical-eligibility.yml
coverage:
  checked: '2026-08-23'
  detail: Inquis Medical sells clinical hardware — the AVENTUS thrombectomy catheter system used at the point of care — and ships no software product to integrate with; inquismedical.com is a single WordPress marketing host with no api./developer./docs./dev./app./portal./partners. subdomain in DNS (all NXDOMAIN), the whole /.well-known/ directory is answered by a 403 WAF interstitial, and the only machine-readable JSON on the domain is the stock WordPress core REST API at /wp-json/, which is the CMS and not an Inquis Medical product API.
  evidence:
  - status: 404
    url: https://inquismedical.com/openapi.json
  - status: 404
    url: https://inquismedical.com/swagger.json
  - status: 404
    url: https://inquismedical.com/graphql
  - status: 404
    url: https://inquismedical.com/llms.txt
  - status: 404
    url: https://inquismedical.com/.well-known/security.txt
  - status: 403
    url: https://inquismedical.com/.well-known/agent-card.json
  - status: 403
    url: https://inquismedical.com/.well-known/api-catalog
  - status: 200
    url: https://inquismedical.com/wp-json/
  - status: 200
    url: https://github.com/InquisMedical
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'Inquis Medical is a privately funded medical device company founded in 2020 and headquartered at 1530 O''Brien Drive in Menlo Park, California, dedicated to advancing the treatment of venous thromboembolic disease (VTE). Its flagship product, the AVENTUS Precision Thrombectomy System, is a single-catheter mechanical thrombectomy platform that combines a directional intelligent tip with an integrated 5F navigation catheter and dilator, TrueClot proprietary tissue-sensing that gives the operator real-time feedback on what the catheter tip is engaging (wall latch, lollipops, clogs), and in-line filtration with autologous blood reinfusion that reduces blood loss without capital equipment. The AVENTUS Thrombectomy System received FDA 510(k) clearance for peripheral indications and, in June 2025, for the treatment of pulmonary embolism; the company also ships the AVENTUS Introducer Sheath and the AVENTUS Clot Management System. Inquis raised a $40 million Series B in 2024 and a $75
  million Series C to scale commercial adoption. Inquis Medical is a clinical hardware company: it publishes no public developer program, API documentation, SDK, or machine-readable API contract, and its public GitHub organization holds a single empty embedded-firmware repository.'
image: https://inquismedical.com/wp-content/uploads/2025/10/Inquis-Medical-logo-reverse-rgb-e1760390408126.png
layout: provider
modified: '2026-08-23'
name: Inquis Medical
nav: Providers
network: true
overview: 'Inquis Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Thrombectomy, and Interventional Radiology.


  Inquis Medical''s developer surface includes engineering blog, support, FAQ, YouTube channel, and 15 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inquis-medical/inquis-medical-2026-09-02T145915.png
security:
- kind: domain-security
  name: Inquis Medical Domain Security
  slug: inquis-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inquis-medical
tags:
- Company
- Healthcare
- Medical Devices
- Thrombectomy
- Interventional Radiology
- Cardiovascular
- Pulmonary Embolism
- Catheters
- Clinical Trials
- Medical Hardware
website: https://inquismedical.com/
---
