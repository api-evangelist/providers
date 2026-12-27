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
  href: https://artifacts.apis.io/ancora-heart/security/ancora-heart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ancora-heart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ancoraheart.com/
- group: company
  title: ''
  type: About
  url: https://www.ancoraheart.com/about-us/
- group: operate
  title: ''
  type: Support
  url: https://www.ancoraheart.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.ancoraheart.com/in-the-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ancoraheart.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ancoraheart.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ancoraheart.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/24214239/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AncoraHeart
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCufcpLIcuygJzvUs1tlHwUA
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/AncoraHeart
- group: commercial
  href: https://artifacts.apis.io/ancora-heart/terms/ancora-heart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ancora-heart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ancora-heart/privacy/ancora-heart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ancora-heart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ancora-heart/eligibility/ancora-heart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ancora-heart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ancora-heart/ai-preferences/ancora-heart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ancora-heart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ancora-heart/data-license/ancora-heart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ancora-heart-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Ancora Heart manufactures an implantable cardiac device (the AccuCinch Ventricular Restoration System) and runs ancoraheart.com purely as a WordPress marketing and clinical-trial information site; the only machine-readable endpoint on the domain is the WordPress core REST API that ships with the CMS, and every contract-discovery path returns the site's soft-404 HTML shell with a 200.
  evidence:
  - status: 200
    url: https://www.ancoraheart.com/openapi.json
  - status: 200
    url: https://www.ancoraheart.com/this-path-definitely-does-not-exist-9x8z7
  - status: 200
    url: https://www.ancoraheart.com/.well-known/agent-card.json
  - status: 404
    url: https://www.ancoraheart.com/.well-known/security.txt
  - status: 404
    url: https://www.ancoraheart.com/llms.txt
  - status: 200
    url: https://www.ancoraheart.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Ancora Heart, Inc. is a privately held medical device company headquartered at 4001 Burton Drive, Santa Clara, California, developing transcatheter therapies for people living with heart failure. Its lead product is the AccuCinch Ventricular Restoration System, a completely transcatheter implant designed to reduce the size of an enlarged left ventricle and restore cardiac structure and function in patients with heart failure with reduced ejection fraction (HFrEF) who remain symptomatic on guideline-directed medical therapy. The device is investigational and is being evaluated in the CORCINCH-HF study (NCT04331769), a prospective randomized international trial enrolling up to 400 patients across as many as 80 centers, alongside the CORCINCH-EU program in Europe. Ancora Heart is a medical device manufacturer rather than a software company: it publishes a marketing and clinical-information website for patients and physicians, and operates no public developer program, API, or SDK.'
image: https://www.ancoraheart.com/wp-content/themes/ancora/public/images/NEW_AncoraLogo_Color.svg
layout: provider
modified: '2026-08-06'
name: Ancora Heart
nav: Providers
network: true
overview: 'Ancora Heart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and Heart Failure.


  Ancora Heart''s developer surface includes support, engineering blog, YouTube channel, and 14 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ancora-heart/ancora-heart-2026-08-07T161356.png
security:
- kind: domain-security
  name: Ancora Heart Domain Security
  slug: ancora-heart-domain-security
  summary_line: TLSv1.3
slug: ancora-heart
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- Heart Failure
- Clinical Trials
- Transcatheter Therapy
- Medical Technology
website: https://www.ancoraheart.com/
---
