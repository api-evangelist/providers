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
- group: other
  href: https://artifacts.apis.io/biddingx/hosts/biddingx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biddingx-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.biddingx.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.biddingx.com/introduction/team
- group: auth
  href: https://artifacts.apis.io/biddingx/security/biddingx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biddingx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biddingx.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.biddingx.com/en/about
- group: docs
  title: ''
  type: APIReference
  url: https://www.biddingx.com/en/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://www.biddingx.com/en/services
- group: operate
  title: ''
  type: Support
  url: https://www.biddingx.com/en/contact_us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biddingx.com/en/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biddingx.com/en/data_protection_policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/biddingx
- group: commercial
  href: https://artifacts.apis.io/biddingx/terms/biddingx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biddingx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biddingx/privacy/biddingx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biddingx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biddingx/eligibility/biddingx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biddingx-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/biddingx/data-license/biddingx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biddingx-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://equityzen.com/company/biddingx
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-28'
description: BiddingX is China’s award‑winning and advanced marketing technology platform with a performance‑driven AI algorithm. It empowers global marketers to effectively advertise in China, handling 50 billion bid requests per day and reaching 99 % of Chinese netizens, with 1 billion unique users.
layout: provider
modified: '2026-09-28'
name: Biddingx
nav: Providers
network: true
overview: 'Biddingx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Programmatic, DSP, and Artificial Intelligence.


  Biddingx''s developer surface includes documentation, API reference, getting-started guide, support, and 12 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biddingx/biddingx-2026-10-11T182933.png
security:
- kind: domain-security
  name: Biddingx Domain Security
  slug: biddingx-domain-security
  summary_line: TLSv1.3 · HSTS
slug: biddingx
tags:
- Company
- Marketing
- Programmatic
- DSP
- Artificial Intelligence
website: https://www.biddingx.com
---
