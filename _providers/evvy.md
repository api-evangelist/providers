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
  type: BlogRSS
  url: https://www.evvy.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/evvy/security/evvy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evvy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evvy.com
- group: company
  title: ''
  type: Blog
  url: https://www.evvy.com/ask
- group: operate
  title: ''
  type: Support
  url: https://support.evvy.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.evvy.com/shop-all
- group: start
  title: ''
  type: Login
  url: https://my.evvy.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evvy.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evvy.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.evvy.com/about
- group: agent
  href: https://artifacts.apis.io/evvy/llms/evvy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evvy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/evvy/terms/evvy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evvy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evvy/privacy/evvy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evvy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evvy/eligibility/evvy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evvy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evvy/ai-preferences/evvy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evvy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evvy/data-license/evvy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evvy-data-license.yml
created: '2026-07-17'
description: Evvy is a women's health company offering at-home vaginal microbiome testing and personalized care. Its CLIA-certified metagenomic (mNGS) Vaginal Health Test identifies over 700 bacteria and fungi from a self-collected sample, with results reviewed by licensed clinicians who deliver personalized insights and clinician-designed treatment programs for conditions such as bacterial vaginosis, aerobic vaginitis, yeast infections, recurrent UTIs, and fertility-related concerns. Evvy also sells a line of vaginal health products including probiotics and boric-acid, hyaluronic-acid, and probiotic suppositories, plus a provider program for clinicians and a large library of science-backed educational content. Backed by General Catalyst, Evvy was surfaced as a portfolio company and added to the API Evangelist network. Evvy is a direct-to-consumer health and e-commerce business and does not currently publish a public developer API, OpenAPI, or SDK surface.
image: https://cdn.prod.website-files.com/60a1cd099a728eed5b4a7cdf/60ee4d8bca56740485fd865e_Site%20Preview%20(1).jpg
layout: provider
modified: '2026-10-06'
name: Evvy
nav: Providers
network: true
overview: 'Evvy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Women''s Health, Diagnostics, and Microbiome.


  Evvy''s developer surface includes engineering blog, support, pricing, and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.7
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
screenshot: https://apis.io/screenshots/evvy/evvy-2026-07-25T213824.png
security:
- kind: domain-security
  name: Evvy Domain Security
  slug: evvy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evvy
tags:
- Company
- Health
- Women's Health
- Diagnostics
- Microbiome
- Testing
- Telehealth
- Consumer Health
- E-Commerce
website: https://www.evvy.com
---
