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
  href: https://artifacts.apis.io/space-forge/llms/space-forge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/space-forge-llms.txt
- group: agent
  href: https://artifacts.apis.io/space-forge/well-known/space-forge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/space-forge-well-known.yml
- group: other
  href: https://artifacts.apis.io/space-forge/hosts/space-forge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/space-forge-hosts.yml
- group: other
  href: https://artifacts.apis.io/space-forge/vendors/space-forge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/space-forge-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spaceforge.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.spaceforge.com/press
- group: auth
  href: https://artifacts.apis.io/space-forge/security/space-forge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/space-forge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spaceforge.com
coverage:
  checked: '2026-12-18'
  detail: GraphQL endpoint returns Shopify schema, not specific to Space Forge, indicating no provider-owned contract.
  evidence:
  - status: 200
    url: https://store.spaceforge.com/api/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Space Forge — Advanced materials, made in space. High-quality compound-semiconductor substrates manufactured in the space environment. The company develops and produces compound-semiconductor substrates using space manufacturing techniques, enabling superior material properties for aerospace and technology applications.
image: https://www.spaceforge.com/assets/og-image.jpg
layout: provider
modified: '2026-12-17'
name: Space Forge
nav: Providers
network: true
overview: Space Forge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Advanced Materials, In-Space Manufacturing, and Substrates.
random_paper: 20
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 5.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Space Forge Domain Security
  slug: space-forge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: space-forge
tags:
- Semiconductors
- Advanced Materials
- In-Space Manufacturing
- Substrates
website: https://spaceforge.com
---
