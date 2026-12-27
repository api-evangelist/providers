---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- group: commercial
  href: https://artifacts.apis.io/listsignal-com/plans/listsignal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listsignal-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/listsignal-com/llms/listsignal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listsignal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/listsignal-com/hosts/listsignal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listsignal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/listsignal-com/vendors/listsignal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listsignal-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://listsignal.com/top/security
- group: company
  title: ''
  type: Newsroom
  url: https://listsignal.com/top/media
- group: start
  title: ''
  type: Login
  url: https://listsignal.com/users/log-in
- group: auth
  href: https://artifacts.apis.io/listsignal-com/security/listsignal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listsignal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listsignal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://listsignal.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://listsignal.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://listsignal.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://listsignal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://listsignal.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://listsignal.com/openapi.json
  - status: 401
    url: https://listsignal.com/mcp
  - status: 200
    url: https://listsignal.com/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: ListSignal provides live business intelligence for online businesses, offering real‑time domain, technology, revenue, and hiring signals. It scans millions of domains daily, covering Shopify stores, SaaS products, agencies, and other digital enterprises. Users can access data via a dashboard or API without credit or token limits, enabling market research, lead generation, and competitive analysis.
image: https://listsignal.com/og-card.png
layout: provider
modified: '2026-11-17'
name: ListSignal
nav: Providers
network: true
overview: 'ListSignal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Intelligence, Data Analytics, Software-as-a-Service, and E-Commerce.


  ListSignal''s developer surface includes documentation, API reference, pricing, and 11 more developer resources.'
plans:
- name: ListSignal Plans Pricing
  plan_count: 5
  slug: listsignal-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listsignal-com/listsignal-com-2026-12-08T224928.png
security:
- kind: domain-security
  name: ListSignal Domain Security
  slug: listsignal-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: listsignal-com
tags:
- Company
- Business Intelligence
- Data Analytics
- Software-as-a-Service
- E-Commerce
website: https://listsignal.com/
---
