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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Mezcla e‑commerce platform, documented at https://eatmezcla.com/api
  name: Mezcla API
  slug: mezcla-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mezcla/llms/mezcla-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mezcla-llms.txt
- group: agent
  href: https://artifacts.apis.io/mezcla/well-known/mezcla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mezcla-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eatmezcla.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.eatmezcla.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://eatmezcla.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://eatmezcla.com/account/login
- group: other
  href: https://artifacts.apis.io/mezcla/hosts/mezcla-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mezcla-hosts.yml
- group: other
  href: https://artifacts.apis.io/mezcla/vendors/mezcla-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mezcla-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mezcla/security/mezcla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mezcla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eatmezcla.com
coverage:
  detail: The website serves Shopify interstitial JavaScript and no machine‑readable API spec could be retrieved.
  evidence:
  - status: 200
    url: https://www.eatmezcla.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: 'Mezcla is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: http://eatmezcla.com/cdn/shop/files/Mezcla_Web_Preview.png?v=1781012446
layout: provider
modified: '2026-12-15'
name: Mezcla
nav: Providers
network: true
overview: Mezcla is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Protein Bars, Plant‑based Snacks, Gluten-Free, Wholesale, and Online Retail.
random_paper: 36
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.9
  facets:
    access_clarity: 27.7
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
  previous_composite: 1.5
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
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mezcla Domain Security
  slug: mezcla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mezcla
tags:
- Protein Bars
- Plant‑based Snacks
- Gluten-Free
- Wholesale
- Online Retail
website: https://www.eatmezcla.com
---
