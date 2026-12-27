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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://sendcutsend.com
- group: start
  title: ''
  type: SignUp
  url: https://app.sendcutsend.com/customer#/quote?action=register
- group: start
  title: ''
  type: Login
  url: https://app.sendcutsend.com/customer#/quote?action=login
- group: commercial
  title: ''
  type: Pricing
  url: https://sendcutsend.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://sendcutsend.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://sendcutsend.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://sendcutsend.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendcutsend.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendcutsend.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/sendcutsend/llms/sendcutsend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendcutsend-llms.txt
- group: auth
  href: https://artifacts.apis.io/sendcutsend/security/sendcutsend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendcutsend-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sendcutsend/terms/sendcutsend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendcutsend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendcutsend/privacy/sendcutsend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sendcutsend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sendcutsend/eligibility/sendcutsend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendcutsend-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sendcutsend/data-license/sendcutsend-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendcutsend-data-license.yml
created: '2026-07-17'
description: SendCutSend is a rapid custom manufacturing service offering online sheet metal fabrication, laser cutting, waterjet cutting, CNC machining, CNC bending, tapping, hardware installation, and finishing across 175+ materials, with instant online pricing from uploaded STEP or DXF files and parts delivered in as little as a few days. Customers quote, configure, and order parts through the app.sendcutsend.com web application. The company reached a $1.01B valuation following a $110M investment co-led by Sequoia, Paradigm, and Patrick and John Collison. SendCutSend does not currently publish a public developer API; this profile captures its public web, pricing, and content surface for the API Evangelist network.
image: https://sendcutsend.com/wp-content/uploads/2024/01/home-hero-feb21-mobile@1.5x.jpg
layout: provider
modified: '2026-07-21'
name: SendCutSend
nav: Providers
network: true
overview: 'SendCutSend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Laser Cutting, Sheet Metal Fabrication, and CNC Machining.


  SendCutSend''s developer surface includes signup flow, pricing, engineering blog, support, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sendcutsend/sendcutsend-2026-09-02T154839.png
security:
- kind: domain-security
  name: SendCutSend Domain Security
  slug: sendcutsend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sendcutsend
tags:
- Company
- Manufacturing
- Laser Cutting
- Sheet Metal Fabrication
- CNC Machining
- Waterjet Cutting
- Custom Manufacturing
- On-Demand Manufacturing
website: https://sendcutsend.com
---
