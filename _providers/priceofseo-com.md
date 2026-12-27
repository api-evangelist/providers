---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Price of SEO Agentic Access
  operation_count: 4
  slug: priceofseo-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 2
apis:
- description: Stateless remote MCP JSON-RPC 2.0 server exposing the estimate_price_of_seo tool anonymously.
  name: Price of SEO MCP Server
  slug: price-of-seo-mcp-server
- description: A2A JSON-RPC 2.0 agent advertised by the provider agent card at /.well-known/agent-card.json, with one skill that estimates SEO cost ranges.
  name: Price of SEO A2A Agent
  slug: price-of-seo-a2a-agent
- baseURL: https://priceofseo.com
  baseurl_source: declared
  description: The A2a API from Price of SEO, for a2a.
  name: Price of SEO A2a API
  slug: priceofseo-com-a2a-api
- baseURL: https://priceofseo.com
  baseurl_source: declared
  description: The Calculate API from Price of SEO, for calculate.
  name: Price of SEO Calculate API
  slug: priceofseo-com-calculate-api
- baseURL: https://priceofseo.com
  baseurl_source: declared
  description: The Mcp API from Price of SEO, for mcp.
  name: Price of SEO MCP API
  slug: priceofseo-com-mcp-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/priceofseo-com/agentic-access/priceofseo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/priceofseo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/priceofseo-com/plans/priceofseo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/priceofseo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/priceofseo-com/rules/priceofseo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/priceofseo-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/priceofseo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/priceofseo-com/conventions/priceofseo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/priceofseo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/priceofseo-com/conformance/priceofseo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/priceofseo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/priceofseo-com/llms/priceofseo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/priceofseo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/priceofseo-com/a2a/priceofseo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/priceofseo-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/priceofseo-com/mcp/priceofseo-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/priceofseo-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/priceofseo-com/hosts/priceofseo-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/priceofseo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/priceofseo-com/vendors/priceofseo-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/priceofseo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/priceofseo-com/security/priceofseo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/priceofseo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://priceofseo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://priceofseo.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://priceofseo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://priceofseo.com/contact/
- group: docs
  title: ''
  type: Documentation
  url: https://priceofseo.com/openapi.json
created: '2026-12-23'
description: Price of SEO (priceofseo.com, its agent card names it Price of SEO Estimator) is a free calculator and set of guides showing what businesses can expect to pay for SEO monthly, per project or by the hour, built from published market surveys, price guides and directories. It publishes an anonymous public calculator API described by its own OpenAPI, a stateless MCP server and an A2A agent that return US dollar cost bands by business scope and market competition.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Stateless MCP JSON-RPC 2.0 server (serverInfo priceofseo-calc 1.0.0) documented in the provider's own OpenAPI as POST /api/v1/mcp. Anonymous initialize and tools/list both answered 200 on 2026-12-23 a
  name: Price of SEO MCP Server
  slug: priceofseo-calc
modified: '2026-12-23'
name: Price of SEO
nav: Providers
network: true
overview: 'Price of SEO publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Calculate API, MCP API, and 2 more. Tagged areas include Company, SEO, Pricing, Calculators, and Marketing.


  The Price of SEO catalog on APIs.io includes 1 Spectral governance ruleset.


  Price of SEO''s developer surface includes support, documentation, and 15 more developer resources.'
plans:
- name: Price of SEO Plans Pricing
  plan_count: 1
  slug: priceofseo-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Price of SEO Rate Limits
  slug: priceofseo-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Price of SEO API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: priceofseo-com-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 48.9
    developer_ergonomics: 15.7
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Price of SEO Authentication
  slug: priceofseo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Price of SEO Domain Security
  slug: priceofseo-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: estimate-seo-cost
  slug: priceofseo-com-estimate-seo-cost
  url: https://artifacts.apis.io/priceofseo-com/skills/priceofseo-com-estimate-seo-cost.md
slug: priceofseo-com
tags:
- Company
- SEO
- Pricing
- Calculators
- Marketing
- MCP
- A2A
website: https://priceofseo.com/
---
