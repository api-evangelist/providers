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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for ForthClear liquidation marketplace
  name: ForthClear API
  slug: forthclear-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/forthclear-io/plans/forthclear-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forthclear-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/forthclear-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/forthclear-io/lifecycle/forthclear-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/forthclear-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/forthclear-io/conformance/forthclear-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forthclear-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/forthclear-io/llms/forthclear-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forthclear-io-llms.txt
- group: other
  href: https://artifacts.apis.io/forthclear-io/a2a/forthclear-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/forthclear-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/forthclear-io/mcp/forthclear-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/forthclear-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/forthclear-io/well-known/forthclear-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/forthclear-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/forthclear-io/well-known/forthclear-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forthclear-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/forthclear-io/hosts/forthclear-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forthclear-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/forthclear-io/vendors/forthclear-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forthclear-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://forthclear.io/status
- group: docs
  title: ''
  type: Documentation
  url: https://forthclear.io/guides/how-to-resell-overstock
- group: operate
  title: ''
  type: ChangeLog
  url: https://forthclear.io/changelog
- group: auth
  href: https://artifacts.apis.io/forthclear-io/security/forthclear-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forthclear-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forthclear.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://forthclear.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://forthclear.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://forthclear.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://forthclear.io/blog
- group: operate
  title: ''
  type: Support
  url: https://forthclear.io/contact
created: '2026-11-08'
description: ForthClear is a B2B surplus inventory marketplace operated by Forthcast, LLC. It enables merchants to list excess inventory for bulk buyers to request quotes or purchase via card checkout. Sellers pay a 5% fee only when items sell, while buyers incur no platform fees. The platform processes payments through Stripe and does not take ownership of listed goods.
image: https://forthclear.io/static/images/forthclear-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.forthclear.io.
  name: ForthClear MCP Server
  slug: forthclear-io-mcp-yml
modified: '2026-11-08'
name: ForthClear
nav: Providers
network: true
overview: 'ForthClear is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Marketplace, Inventory, Liquidation, and Surplus.


  ForthClear''s developer surface includes documentation, changelog, pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: ForthClear Plans Pricing
  plan_count: 1
  slug: forthclear-io-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 27.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forthclear-io/forthclear-io-2026-12-08T210521.png
security:
- kind: domain-security
  name: ForthClear Domain Security
  slug: forthclear-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: forthclear-io-main
  slug: forthclear-io-main
  url: https://artifacts.apis.io/forthclear-io/skills/forthclear-io-main.md
slug: forthclear-io
tags:
- B2B
- Marketplace
- Inventory
- Liquidation
- Surplus
website: https://forthclear.io/
---
