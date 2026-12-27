---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Eveoy Agentic Access
  operation_count: 4
  slug: eveoy-com-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.eveoy.com
  baseurl_source: declared
  description: The Mcp API from Eveoy — 3 operation(s) for mcp.
  name: Eveoy MCP API
  slug: eveoy-com-mcp-api
- baseURL: https://www.eveoy.com
  baseurl_source: declared
  description: The Order API from Eveoy — 1 operation(s) for order.
  name: Eveoy Order API
  slug: eveoy-com-order-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/eveoy-com/capabilities/eveoy-com-capability-edges.yml
  title: Eveoy Business Capability Map
  type: CapabilityMap
  url: capabilities/eveoy-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eveoy-com/agentic-access/eveoy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eveoy-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/eveoy-com/plans/eveoy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eveoy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eveoy-com/rules/eveoy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eveoy-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/eveoy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eveoy-com/errors/eveoy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eveoy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eveoy-com/conformance/eveoy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eveoy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eveoy-com/llms/eveoy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eveoy-com-llms.txt
- group: build
  href: https://artifacts.apis.io/eveoy-com/mcp/eveoy-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/eveoy-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/eveoy-com/mcp/eveoy-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eveoy-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eveoy-com/well-known/eveoy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eveoy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eveoy-com/hosts/eveoy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eveoy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eveoy-com/vendors/eveoy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eveoy-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eveoy-com/scopes/eveoy-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eveoy-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/eveoy-com/authentication/eveoy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eveoy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eveoy-com/security/eveoy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eveoy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eveoy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.eveoy.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.eveoy.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.eveoy.com/api
- group: company
  title: ''
  type: Blog
  url: https://www.eveoy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eveoy.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eveoy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eveoy.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.eveoy.com/support
- group: build
  title: ''
  type: Postman
  url: https://www.eveoy.com/postman
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://eveoy.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.eveoy.com/.well-known/agent-skills/index.json
created: '2026-11-07'
description: Eveoy provides in‑store customer photo collection, product sampling, and buy‑and‑try programs that connect brands with real shoppers. Their platform lets brands select stores, dates, and shopper numbers, then receive authentic verified visits, photos, and receipts without bots or clicks. With a community of over 575,000 shoppers, Eveoy turns offline retail experiences into measurable marketing data, offering real‑world insights, auto refunds, and zero‑click verification for advertisers.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/tpTdtbOUG3drEh0J2nMLZe2RW3O2/social-images/social-1777854282808-LOGO_TM-01.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.eveoy.com requiring OAuth.
  name: Eveoy MCP Server
  slug: eveoy-com-mcp-yml
modified: '2026-11-07'
name: Eveoy
nav: Providers
network: true
overview: 'Eveoy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP API and Order API. Tagged areas include Customer Photos, In Store Sampling, Buy and Try, Marketing, and Retail.


  The Eveoy catalog on APIs.io includes 1 Spectral governance ruleset.


  Eveoy''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, support, and 22 more developer resources.'
plans:
- name: Eveoy Plans Pricing
  plan_count: 3
  slug: eveoy-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Eveoy Rate Limits
  slug: eveoy-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Eveoy API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: eveoy-com-rules
scopes:
- name: Eveoy Scopes
  scope_count: 3
  slug: eveoy-com-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 24
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 51.7
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Eveoy Authentication
  slug: eveoy-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Eveoy Domain Security
  slug: eveoy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: human-order
  slug: human-order
  url: https://artifacts.apis.io/eveoy-com/skills/human-order.md
- name: start-checkout-proof
  slug: start-checkout-proof
  url: https://artifacts.apis.io/eveoy-com/skills/start-checkout-proof.md
- name: start-checkout-rollout
  slug: start-checkout-rollout
  url: https://artifacts.apis.io/eveoy-com/skills/start-checkout-rollout.md
- name: start-checkout-starter
  slug: start-checkout-starter
  url: https://artifacts.apis.io/eveoy-com/skills/start-checkout-starter.md
slug: eveoy-com
tags:
- Customer Photos
- In Store Sampling
- Buy and Try
- Marketing
- Retail
website: https://www.eveoy.com/
---
