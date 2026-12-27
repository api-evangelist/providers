---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/decorte-future-industries/security/decorte-future-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decorte-future-industries-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/decorte-future-industries/plans/decorte-future-industries-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decorte-future-industries-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://decorte.co.uk/news?format=rss
- group: company
  title: ''
  type: Website
  url: https://decorte.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://decorte.co.uk/news
- group: operate
  title: ''
  type: Support
  url: mailto:support@sonus.health
- group: start
  title: ''
  type: SignUp
  url: https://app.sonus.health/auth/entry
- group: start
  title: ''
  type: Login
  url: https://app.sonus.health/auth/entry
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sonus.health/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonus.health/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonus.health/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://raw.githubusercontent.com/api-evangelist/decorte-future-industries/refs/heads/main/llms/decorte-future-industries-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/decorte-future-industries/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/DecorteFuture
- group: auth
  title: ''
  type: DomainSecurity
  url: https://raw.githubusercontent.com/api-evangelist/decorte-future-industries/refs/heads/main/security/decorte-future-industries-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/decorte-future-industries/terms/decorte-future-industries-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/decorte-future-industries-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/decorte-future-industries/privacy/decorte-future-industries-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/decorte-future-industries-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/decorte-future-industries/eligibility/decorte-future-industries-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/decorte-future-industries-eligibility.yml
created: '2026-07-17'
description: 'Decorte Future Industries (DFI) is a UK healthtech company building AI that extracts clinical health signals from sound. Its technology turns the microphone in an ordinary smartphone into a screening device, analyzing audio to detect signs of heart, breathing, brain, and gut conditions at a standard targeting in-clinic specialist examinations. DFI''s first commercial product, Sonus Health, is a veterinary heart-screening platform: clinics and pet owners record 30 seconds of heart sound from dogs (cats and horses coming soon) with a phone, and AI returns heart rate, heart rate variability, murmur detection, and a composite Heart Health Score in seconds, with a full report reviewed by a board-certified veterinary cardiologist within 48 hours. Sonus Health ships as iOS and Android apps for pet owners and a web dashboard for veterinary clinics.'
image: https://decorte.co.uk/favicon.ico
layout: provider
modified: '2026-10-06'
name: Decorte Future Industries
nav: Providers
network: true
overview: 'Decorte Future Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Artificial Intelligence, Diagnostics, and Veterinary.


  Decorte Future Industries'' developer surface includes engineering blog, support, signup flow, pricing, and 14 more developer resources.'
plans:
- name: Decorte Future Industries Plans Pricing
  plan_count: 3
  slug: decorte-future-industries-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 21.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/decorte-future-industries/decorte-future-industries-2026-07-25T211536.png
security:
- kind: domain-security
  name: Decorte Future Industries Domain Security
  slug: decorte-future-industries-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: decorte-future-industries
tags:
- Company
- Health Tech
- Artificial Intelligence
- Diagnostics
- Veterinary
- Digital Health
- Audio Analysis
- Mobile
website: https://decorte.co.uk/
---
