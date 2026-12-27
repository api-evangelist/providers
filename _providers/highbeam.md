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
  url: https://www.highbeam.com
- group: company
  title: ''
  type: Blog
  url: https://www.highbeam.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.highbeam.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.highbeam.com/qualify
- group: start
  title: ''
  type: Login
  url: https://app.highbeam.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.highbeam.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.highbeam.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/highbeam/security/highbeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highbeam-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/highbeam/llms/highbeam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highbeam-llms.txt
- group: commercial
  href: https://artifacts.apis.io/highbeam/terms/highbeam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/highbeam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/highbeam/privacy/highbeam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/highbeam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/highbeam/eligibility/highbeam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/highbeam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/highbeam/ai-preferences/highbeam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/highbeam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/highbeam/data-license/highbeam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/highbeam-data-license.yml
created: '2026-07-17'
description: Highbeam is a business banking and finance platform built for modern consumer brands (direct-to-consumer and e-commerce). It brings together operating and high-yield accounts, a charge card that pays cashback on advertising spend, working capital and credit lines, automated bill pay, and spend intelligence, alongside Luma, an applied-AI finance assistant. Banking services are delivered through partner banks (Thread Bank, member FDIC) and Airwallex. Highbeam is based in New York City. As of this profile it publishes no public developer API, developer portal, or machine-readable API specification; this entry captures the company identity, its public web properties, and a live domain-security probe.
image: https://cdn.prod.website-files.com/63d267912f9b4a0465ec5c14/67dc518a89a4109c7f50ee36_Open-Graph-Image-Option-3.png
layout: provider
modified: '2026-07-19'
name: Highbeam
nav: Providers
network: true
overview: 'Highbeam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Fintech, Business Banking, and Financial Services.


  Highbeam''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/highbeam/highbeam-2026-07-25T221157.png
security:
- kind: domain-security
  name: Highbeam Domain Security
  slug: highbeam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: highbeam
tags:
- Company
- Banking
- Fintech
- Business Banking
- Financial Services
- E-Commerce
- Working Capital
- Consumer Brand
website: https://www.highbeam.com
---
