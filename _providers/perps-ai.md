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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer guide for Hyperliquid REST API, WebSocket feeds, and SDKs.
  name: Hyperliquid API
  slug: hyperliquid-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/perps-ai/security/perps-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/perps-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/perps-ai/llms/perps-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perps-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/perps-ai/well-known/perps-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perps-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/perps-ai/well-known/perps-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perps-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/perps-ai/hosts/perps-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perps-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/perps-ai/vendors/perps-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perps-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://perps.ai/media/globe-li/explainer-elevenlabs-20260916-391d4c76.mp4
- group: docs
  title: ''
  type: Documentation
  url: https://perps.ai/learn/category/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://perps.ai/learn/passivbot-hyperliquid-guide
- group: auth
  href: https://artifacts.apis.io/perps-ai/security/perps-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perps-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perps-ai/security/perps-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perps-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perps.ai/
coverage:
  checked: '2026-11-20'
  detail: API documentation is served as a JavaScript‑rendered Next.js site with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://perps.ai/learn/hyperliquid-api-guide
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: perps.ai is the definitive Hyperliquid ecosystem directory, providing comprehensive listings of DeFi protocols, DEXs, lending platforms, yield vaults, and tools on HyperEVM and HyperCore. It offers independent analysis, project overviews, and up-to-date information for traders and developers interested in perpetual futures and the broader Hyperliquid landscape.
image: https://perps.ai/en/opengraph-image?985dc8a2322ebf93
layout: provider
modified: '2026-11-20'
name: perps.ai
nav: Providers
network: true
overview: 'perps.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Hyperliquid, Ecosystem, Perpetual Futures, and Directory.


  perps.ai''s developer surface includes documentation, getting-started guide, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: perps.ai Domain Security
  slug: perps-ai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: perps.ai Vulnerability Disclosure
  slug: perps-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: perps-ai
tags:
- DeFi
- Hyperliquid
- Ecosystem
- Perpetual Futures
- Directory
website: https://perps.ai/
---
