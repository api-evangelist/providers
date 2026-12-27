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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/realmint-io/llms/realmint-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realmint-io-llms.txt
- group: other
  href: https://artifacts.apis.io/realmint-io/a2a/realmint-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/realmint-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/realmint-io/well-known/realmint-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realmint-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/realmint-io/hosts/realmint-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realmint-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/realmint-io/vendors/realmint-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realmint-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/realmint-io/security/realmint-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realmint-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realmint.io/
- group: other
  title: ''
  type: Developers
  url: https://realmint.io/developers
- group: company
  title: ''
  type: Blog
  url: https://realmint.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realmint.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realmint.io/terms
coverage:
  checked: '2026-11-22'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://realmint.io/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Realmint is an AI-driven investment platform that enables users to buy, manage, and trade real‑world assets (RWAs) on multiple blockchains through a single interface. The service provides automated routing to select the fastest, cheapest, and most secure paths, with built‑in safety checks for contract security, slippage, and liquidity depth. Realmint targets both institutional and retail participants, offering a seamless experience for deploying and managing tokenized assets, while emphasizing compliance and transparency.
image: https://realmint.io/og-image.png
layout: provider
modified: '2026-11-22'
name: Realmint
nav: Providers
network: true
overview: 'Realmint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Artificial Intelligence, Investment, Real World Assets, and Blockchain.


  Realmint''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Realmint Domain Security
  slug: realmint-io-domain-security
  summary_line: TLSv1.3
slug: realmint-io
tags:
- Fintech
- Artificial Intelligence
- Investment
- Real World Assets
- Blockchain
website: https://realmint.io/
---
