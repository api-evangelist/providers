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
  href: https://artifacts.apis.io/lovepopcards-com/llms/lovepopcards-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lovepopcards-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lovepopcards-com/well-known/lovepopcards-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lovepopcards-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lovepopcards-com/hosts/lovepopcards-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lovepopcards-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lovepopcards-com/vendors/lovepopcards-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lovepopcards-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lovepop.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.lovepop.com/en-US
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lovepop.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lovepop.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.lovepop.com/account/login
- group: auth
  href: https://artifacts.apis.io/lovepopcards-com/security/lovepopcards-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovepopcards-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lovepopcards.com/
- group: commercial
  href: https://artifacts.apis.io/lovepopcards-com/terms/lovepopcards-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lovepopcards-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lovepopcards-com/privacy/lovepopcards-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lovepopcards-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lovepopcards-com/eligibility/lovepopcards-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lovepopcards-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lovepopcards-com/ai-preferences/lovepopcards-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lovepopcards-com-ai-preferences.yml
created: '2026-10-29'
description: Lovepop creates magical pop‑up greeting cards that combine intricate paper engineering with digital design. Founded in 2014, the company offers a range of occasion‑specific cards, custom designs, and a subscription service. Their API provides product catalogs, pricing, and order placement for partners and developers. Lovepop is backed by Techstars and has raised multiple funding rounds.
image: http://www.lovepop.com/cdn/shop/files/Untitled_design_afa45e7d-2d2b-48ce-ad42-2b03716018c7.png?v=1787865585
layout: provider
modified: '2026-10-29'
name: lovepop
nav: Providers
network: true
overview: 'lovepop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Greeting Cards, and Subscription.


  lovepop''s developer surface includes support and 14 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lovepopcards-com/lovepopcards-com-2026-11-03T135056.png
security:
- kind: domain-security
  name: lovepop Domain Security
  slug: lovepopcards-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lovepopcards-com
tags:
- Company
- E-Commerce
- Greeting Cards
- Subscription
website: https://lovepopcards.com/
---
