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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/final-boss-sour/llms/final-boss-sour-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/final-boss-sour-llms.txt
- group: agent
  href: https://artifacts.apis.io/final-boss-sour/well-known/final-boss-sour-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/final-boss-sour-well-known.yml
- group: other
  href: https://artifacts.apis.io/final-boss-sour/hosts/final-boss-sour-hosts.yml
  title: ''
  type: Hosts
  url: hosts/final-boss-sour-hosts.yml
- group: other
  href: https://artifacts.apis.io/final-boss-sour/vendors/final-boss-sour-vendors.yml
  title: ''
  type: Vendors
  url: vendors/final-boss-sour-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finalbosssour.com/policies/terms-of-service
- group: company
  title: ''
  type: Newsroom
  url: https://finalbosssour.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://finalbosssour.com/tools/recurring/login
- group: auth
  href: https://artifacts.apis.io/final-boss-sour/security/final-boss-sour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/final-boss-sour-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finalbosssour.com/
coverage:
  checked: '2026-12-01'
  detail: The homepage returns a JavaScript shell and no machine‑readable API documentation or contract could be retrieved.
  evidence:
  - status: 200
    url: https://finalbosssour.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Final Boss Sour is a Shopify‑powered online candy brand that sells sour‑flavored treats inspired by video‑game boss characters. The site showcases a whimsical storyline, product collections, and a blog, while providing policies, contact info, and social media links. It operates as an e‑commerce storefront without public APIs, focusing on retail sales and brand engagement.
image: http://finalbosssour.com/cdn/shop/files/Artboard_2favicon_4242b083-f93c-4ef1-9ccf-07e49121ca4e.png?v=1687725753
layout: provider
modified: '2026-12-01'
name: Final Boss Sour
nav: Providers
network: true
overview: Final Boss Sour is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 28
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Final Boss Sour Domain Security
  slug: final-boss-sour-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: final-boss-sour
tags:
- Company
website: https://finalbosssour.com/
---
