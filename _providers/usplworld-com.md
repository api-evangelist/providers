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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/usplworld-com/llms/usplworld-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usplworld-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usplworld-com/well-known/usplworld-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usplworld-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usplworld-com/hosts/usplworld-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usplworld-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usplworld-com/vendors/usplworld-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usplworld-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wrogn.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wrogn.com/pages/privacy-policy-for-online-and-offline-stores
- group: company
  title: ''
  type: Newsroom
  url: https://wrogn.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://wrogn.com/account/login
- group: auth
  href: https://artifacts.apis.io/usplworld-com/security/usplworld-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usplworld-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usplworld.com/
- group: commercial
  href: https://artifacts.apis.io/usplworld-com/terms/usplworld-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usplworld-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usplworld-com/privacy/usplworld-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usplworld-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usplworld-com/eligibility/usplworld-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usplworld-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/usplworld-com/ai-preferences/usplworld-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/usplworld-com-ai-preferences.yml
created: '2026-10-25'
description: USPL Wrogn is a fashion and lifestyle brand founded by Virat Kohli, offering a range of apparel and accessories through its online store and retail partners. The company focuses on contemporary designs and collaborations, targeting a youthful market with an emphasis on quality and style.
image: http://wrogn.com/cdn/shop/files/WROGN-LOGO-1.jpg?v=1704889508
layout: provider
modified: '2026-10-25'
name: USPL Wrogn
nav: Providers
network: true
overview: USPL Wrogn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Apparel, Lifestyle, and E-Commerce.
random_paper: 8
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.13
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/usplworld-com/usplworld-com-2026-11-03T145604.png
security:
- kind: domain-security
  name: USPL Wrogn Domain Security
  slug: usplworld-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usplworld-com
tags:
- Company
- Fashion
- Apparel
- Lifestyle
- E-Commerce
website: https://www.usplworld.com/
---
