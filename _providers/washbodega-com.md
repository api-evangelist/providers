---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wash Bodega Agentic Access
  operation_count: 1
  slug: washbodega-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public read‑only APIs for business info, service info, deals and product catalog.
  name: Wash Bodega Public API
  slug: wash-bodega-public-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/washbodega-com/agentic-access/washbodega-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/washbodega-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/washbodega-com/plans/washbodega-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/washbodega-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/washbodega-com/rules/washbodega-com-rules.yml
  title: ''
  type: Spectral
  url: rules/washbodega-com-rules.yml
- group: design
  href: https://artifacts.apis.io/washbodega-com/conformance/washbodega-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/washbodega-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/washbodega-com/llms/washbodega-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/washbodega-com-llms.txt
- group: other
  href: https://artifacts.apis.io/washbodega-com/a2a/washbodega-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/washbodega-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/washbodega-com/mcp/washbodega-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/washbodega-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/washbodega-com/well-known/washbodega-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/washbodega-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/washbodega-com/hosts/washbodega-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/washbodega-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/washbodega-com/vendors/washbodega-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/washbodega-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://washbodega.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://washbodega.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://washbodega.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://washbodega.com/guides
- group: company
  title: ''
  type: Blog
  url: https://washbodega.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://washbodega.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/washbodega-com/security/washbodega-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/washbodega-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://washbodega.com/
- group: operate
  title: ''
  type: Support
  url: https://washbodega.com/contact
created: '2026-11-28'
description: Wash Bodega is a 24‑hour laundromat service operating in Houston, Texas. It offers self‑service laundry, wash‑and‑fold, pickup‑and‑delivery, and commercial laundry solutions for individuals and businesses. Customers can schedule services online, view pricing, and access multiple service areas across the Houston region. The company emphasizes convenience, round‑the‑clock access, and flexible pricing plans.
image: https://washbodega.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at washbodega.com.
  name: Wash Bodega MCP Server
  slug: washbodega-com-mcp-yml
modified: '2026-11-28'
name: Wash Bodega
nav: Providers
network: true
overview: 'Wash Bodega is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Laundry, Houston, 24/7 Service, Pickup and Delivery, and Commercial.


  The Wash Bodega catalog on APIs.io includes 1 Spectral governance ruleset.


  Wash Bodega''s developer surface includes pricing, documentation, engineering blog, API reference, support, and 14 more developer resources.'
plans:
- name: Wash Bodega Plans Pricing
  plan_count: 4
  slug: washbodega-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Wash Bodega API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: washbodega-com-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 25.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wash Bodega Domain Security
  slug: washbodega-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: washbodega-com
tags:
- Laundry
- Houston
- 24/7 Service
- Pickup and Delivery
- Commercial
website: https://washbodega.com/
---
