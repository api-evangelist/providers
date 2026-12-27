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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Siima Agentic Access
  operation_count: 4
  slug: siima-online-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.siima.online
  baseurl_source: declared
  description: The Checkout API from Siima — 1 operation(s) for checkout.
  name: Siima Checkout API
  slug: siima-online-checkout-api
- baseURL: https://api.siima.online
  baseurl_source: declared
  description: The Health API from Siima — 1 operation(s) for health.
  name: Siima Health API
  slug: siima-online-health-api
- baseURL: https://api.siima.online
  baseurl_source: declared
  description: The Plans API from Siima — 2 operation(s) for plans.
  name: Siima Plans API
  slug: siima-online-plans-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/siima-online/capabilities/siima-online-capability-edges.yml
  title: Siima Business Capability Map
  type: CapabilityMap
  url: capabilities/siima-online-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/siima-online/agentic-access/siima-online-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/siima-online-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/siima-online/plans/siima-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siima-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/siima-online/rules/siima-online-rules.yml
  title: ''
  type: Spectral
  url: rules/siima-online-rules.yml
- group: design
  href: https://artifacts.apis.io/siima-online/json-ld/siima-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/siima-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/siima-online/vocabulary/siima-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/siima-online-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/siima-online/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/siima-online/data-model/siima-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/siima-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/siima-online/errors/siima-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/siima-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/siima-online/conformance/siima-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siima-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/siima-online/llms/siima-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siima-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/siima-online/mcp/siima-online-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/siima-online-mcp.yml
- group: agent
  href: https://artifacts.apis.io/siima-online/well-known/siima-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siima-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/siima-online/hosts/siima-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siima-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/siima-online/vendors/siima-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/siima-online-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://siima.online/help
- group: start
  title: ''
  type: Login
  url: https://siima.online/auth/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.siima.online</code
- group: docs
  title: ''
  type: APIReference
  url: https://siima.online/auth/sign-up
- group: auth
  href: https://artifacts.apis.io/siima-online/security/siima-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siima-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siima.online/
created: '2026-11-24'
description: Siima provides a travel eSIM marketplace offering instant activation data plans for over 100 countries. Users can purchase eSIMs online, receive QR codes, and activate them without physical SIM cards. The service includes a data usage calculator, destination guides, business plans, and 24/7 support, with payments processed securely via Stripe. Siima aims to simplify global mobile connectivity for travelers, offering flexible plans, refunds if not installed, and no auto‑renewal.
image: https://siima.online/og.png
json_schemas:
- name: Plan
  property_count: 21
  slug: siima-online-plan
jsonld:
- class_count: 2
  name: Siima Online Context
  property_count: 22
  slug: siima-online-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.siima.online.
  name: Siima MCP Server
  slug: siima-online-mcp-yml
modified: '2026-11-24'
name: Siima
nav: Providers
network: true
overview: 'Siima publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Checkout API, Health API, and Plans API. Tagged areas include Travel, eSIM, Mobile, Connectivity, and Marketplace.


  The Siima catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Siima''s developer surface includes support, API reference, and 19 more developer resources.'
plans:
- name: Siima Plans Pricing
  plan_count: 6
  slug: siima-online-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Siima API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: siima-online-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.81
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Siima Domain Security
  slug: siima-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: siima-online
tags:
- Travel
- eSIM
- Mobile
- Connectivity
- Marketplace
- Company
website: https://siima.online/
---
