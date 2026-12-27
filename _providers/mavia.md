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
- description: Documentation for the Mavia blockchain gaming platform.
  name: Mavia Documentation
  slug: mavia-documentation
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/mavia/packages/mavia-packages.yml
  title: ''
  type: SDKs
  url: packages/mavia-packages.yml
- group: build
  href: https://artifacts.apis.io/mavia/packages/mavia-packages.yml
  title: ''
  type: Packages
  url: packages/mavia-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mavia.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mavia.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mavia.com/getting-started/creating-wallet
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mavia.com/
- group: other
  href: https://artifacts.apis.io/mavia/hosts/mavia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mavia-hosts.yml
- group: other
  href: https://artifacts.apis.io/mavia/vendors/mavia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mavia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mavia/security/mavia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mavia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mavia.com
coverage:
  checked: '2026-12-15'
  detail: No public API documentation or machine‑readable spec is available; the only site is a marketing page.
  evidence:
  - status: 200
    url: https://www.mavia.com/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Mavia is a mobile Web3 multiplayer strategy game developer behind the Heroes of Mavia blockchain gaming platform. The company creates a fantasy‑themed base‑builder experience where players build bases, grow armies, and battle for in‑game resources called Ruby, leveraging blockchain technology for ownership and tokenized assets. The platform offers cross‑play on iOS and Android, integrates crypto economies, and targets the GameFi market with a focus on community‑driven gameplay and NFT collectibles.
image: https://statics.mavia.com/landing/public/seo_mavia.png
layout: provider
modified: '2026-12-15'
name: Mavia
nav: Providers
network: true
overview: 'Mavia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Blockchain, Game FI, Mobile, and Strategy.


  Mavia''s developer surface includes getting-started guide, documentation, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mavia Domain Security
  slug: mavia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mavia
tags:
- Gaming
- Blockchain
- Game FI
- Mobile
- Strategy
website: https://mavia.com
---
