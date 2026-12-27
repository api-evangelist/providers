---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/arcanecore-gg/plans/arcanecore-gg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcanecore-gg-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/arcanecore-gg/mcp/arcanecore-gg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arcanecore-gg-mcp.yml
- group: other
  href: https://artifacts.apis.io/arcanecore-gg/hosts/arcanecore-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcanecore-gg-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcanecore-gg/vendors/arcanecore-gg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcanecore-gg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arcanecore-gg/security/arcanecore-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcanecore-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcanecore.gg/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcanecore.gg/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arcanecore.gg/policies/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://arcanecore.gg/#pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://arcanecore.gg/#roadmap
- group: commercial
  href: https://artifacts.apis.io/arcanecore-gg/terms/arcanecore-gg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arcanecore-gg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arcanecore-gg/privacy/arcanecore-gg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcanecore-gg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arcanecore-gg/eligibility/arcanecore-gg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arcanecore-gg-eligibility.yml
coverage:
  checked: '2026-11-01'
  detail: The site provides a TTRPG campaign display tool but offers no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://arcanecore.gg/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: Arcane Core provides a live tabletop role‑playing game (TTRPG) campaign display platform for game masters and players. It offers initiative tracking, character and map displays, player safety tools, and integration with streaming setups, enabling immersive online and tabletop sessions.
image: https://arcanecore.gg/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at app.arcanecore.gg.
  name: Arcane Core MCP Server
  slug: arcanecore-gg-mcp-yml
modified: '2026-11-01'
name: Arcane Core
nav: Providers
network: true
overview: 'Arcane Core is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include TTRPG, Live-Display, Campaign Management, Gaming, and Web App.


  Arcane Core''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: Arcane Core Plans Pricing
  plan_count: 1
  slug: arcanecore-gg-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.7
    operational_transparency: 2.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/arcanecore-gg/arcanecore-gg-2026-12-08T192736.png
security:
- kind: domain-security
  name: Arcane Core Domain Security
  slug: arcanecore-gg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arcanecore-gg
tags:
- TTRPG
- Live-Display
- Campaign Management
- Gaming
- Web App
website: https://arcanecore.gg/
---
