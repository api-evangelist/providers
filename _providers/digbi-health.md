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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/digbi-health/security/digbi-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digbi-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/digbi-health/well-known/digbi-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/digbi-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/digbi-health/llms/digbi-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digbi-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://digbihealth.com/
- group: company
  title: ''
  type: Blog
  url: https://digbihealth.com/blogs/science-talk
- group: operate
  title: ''
  type: Support
  url: https://digbihealth.com/pages/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://digbihealth.com/pages/privacy-and-accuracy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://digbihealth.com/pages/terms-conditions
- group: start
  title: ''
  type: Login
  url: https://member.digbihealth.com/login
- group: commercial
  href: https://artifacts.apis.io/digbi-health/terms/digbi-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digbi-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digbi-health/privacy/digbi-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digbi-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digbi-health/eligibility/digbi-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digbi-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/digbi-health/data-license/digbi-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digbi-health-data-license.yml
created: '2026-07-17'
description: Digbi Health is a digital therapeutics company delivering a precision-biology virtual clinic for food-related and inflammatory illnesses — obesity, cardiometabolic disease, type 2 diabetes, digestive disorders (IBS, GERD), MSK chronic pain, PCOS, sleep and mental health. Its FoodRx program combines host-genetics and gut-microbiome testing with app-based coaching, precision nutrition, and pre/probiotic therapies, delivered to members through health plans and employers. Digbi Health is backed by Accel. The company operates a consumer-facing storefront and member app rather than a public developer API; this profile captures the public web, agent, and security surfaces observable at digbihealth.com.
image: https://digbihealth.com/cdn/shop/files/playstore_32x32.png
layout: provider
mcp_servers:
- description: Remote MCP server at digbihealth.com over HTTP; 13 tools listed.
  name: Digbi Health MCP Server
  slug: digbi-health
modified: '2026-07-18'
name: Digbi Health
nav: Providers
network: true
overview: 'Digbi Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Therapeutics, Precision Medicine, and Genomics.


  Digbi Health''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digbi-health/digbi-health-2026-08-07T164337.png
security:
- kind: domain-security
  name: Digbi Health Domain Security
  slug: digbi-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digbi-health
tags:
- Company
- Health
- Digital Therapeutics
- Precision Medicine
- Genomics
- Microbiome
- Nutrition
- Chronic Care
- Telehealth
website: https://digbihealth.com/
---
