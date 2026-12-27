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
- description: Electric Skateboard price evidence API
  name: MCP
  slug: mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/electricskateboard-com/llms/electricskateboard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electricskateboard-com-llms.txt
- group: other
  href: https://artifacts.apis.io/electricskateboard-com/hosts/electricskateboard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electricskateboard-com-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://electricskateboard.com/b/sandbox
- group: auth
  href: https://artifacts.apis.io/electricskateboard-com/security/electricskateboard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electricskateboard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://electricskateboard.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://electricskateboard.com/privacy
coverage:
  checked: '2026-11-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found on any discovered host.
  evidence:
  - status: 200
    url: https://electricskateboard.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Electric Skateboard provides a marketplace and information hub for electric skateboards, parts, and related streetwear. The site aggregates prices from hundreds of street shops, offering users real-time price comparisons, discount alerts, and product details. It aims to help enthusiasts find the best deals and stay informed about the latest trends in electric skateboarding and associated apparel.
image: https://electricskateboard.com/og.png
layout: provider
modified: '2026-11-06'
name: Electric Skateboard
nav: Providers
network: true
overview: 'Electric Skateboard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Electric Skateboards, Streetwear, and Pricing.


  Electric Skateboard''s developer surface includes sandbox and 5 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Electric Skateboard Domain Security
  slug: electricskateboard-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: electricskateboard-com
tags:
- Company
- Marketplace
- Electric Skateboards
- Streetwear
- Pricing
website: https://electricskateboard.com/
---
