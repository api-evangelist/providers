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
api_count: 1
apis:
- description: API for Flying Tulip DeFi platform, documented at the developer portal.
  name: Flying Tulip API
  slug: flying-tulip-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/flying-tulip/llms/flying-tulip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flying-tulip-llms.txt
- group: other
  href: https://artifacts.apis.io/flying-tulip/hosts/flying-tulip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flying-tulip-hosts.yml
- group: other
  href: https://artifacts.apis.io/flying-tulip/vendors/flying-tulip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flying-tulip-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flyingtulip.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flyingtulip.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://blog.flyingtulip.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flyingtulip.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/flying-tulip/security/flying-tulip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flying-tulip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flyingtulip.com/
coverage:
  checked: '2026-12-02'
  detail: Documentation site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.flyingtulip.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Flying Tulip is a decentralized finance platform that offers on‑chain lending, yield generation, and trading services. It issues ftUSD, a delta‑neutral stablecoin that maintains a $1 peg while automatically generating yield. Users can deposit tokens to earn yield across lending, borrowing, and staking strategies, and trade assets through an integrated marketplace. The platform emphasizes transparency, composability, and security, providing a scalable foundation for DeFi applications.
image: https://flyingtulip.com/opengraph-image.png
layout: provider
modified: '2026-12-01'
name: Flying Tulip
nav: Providers
network: true
overview: 'Flying Tulip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Lending, Stablecoins, and Yield.


  Flying Tulip''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flying-tulip/flying-tulip-2026-12-08T210228.png
security:
- kind: domain-security
  name: Flying Tulip Domain Security
  slug: flying-tulip-domain-security
  summary_line: TLSv1.3 · HSTS
slug: flying-tulip
tags:
- Company
- DeFi
- Lending
- Stablecoins
- Yield
website: https://flyingtulip.com/
---
