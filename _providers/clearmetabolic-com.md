---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
  score: 5.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ClearMetabolic GLP-1 Cash-Pay Pricing API Agentic Access
  operation_count: 2
  slug: clearmetabolic-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Free, read‑only JSON API aggregating verified cash‑pay pricing for GLP‑1 medications across US telehealth clinics.
  name: GLP-1 Cash-Pay Pricing Index API
  slug: glp-1-cash-pay-pricing-index-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/clearmetabolic-com/agentic-access/clearmetabolic-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clearmetabolic-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clearmetabolic-com/plans/clearmetabolic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearmetabolic-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clearmetabolic-com/rules/clearmetabolic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clearmetabolic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clearmetabolic-com/json-ld/clearmetabolic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearmetabolic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearmetabolic-com/vocabulary/clearmetabolic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearmetabolic-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clearmetabolic-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clearmetabolic-com/data-model/clearmetabolic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearmetabolic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/clearmetabolic-com/conformance/clearmetabolic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearmetabolic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearmetabolic-com/llms/clearmetabolic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearmetabolic-com-llms.txt
- group: build
  href: https://artifacts.apis.io/clearmetabolic-com/mcp/clearmetabolic-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clearmetabolic-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clearmetabolic-com/mcp/clearmetabolic-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clearmetabolic-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/clearmetabolic-com/hosts/clearmetabolic-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clearmetabolic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearmetabolic-com/vendors/clearmetabolic-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clearmetabolic-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clearmetabolic-com/security/clearmetabolic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearmetabolic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearmetabolic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://clearmetabolic.com/research/glp1-pricing-api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearmetabolic.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearmetabolic.com/terms/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://clearmetabolic.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: ClearMetabolic provides a free, read‑only JSON API that aggregates verified cash‑pay pricing for GLP‑1 medications such as semaglutide, tirzepatide, and brand‑name products across more than 100 U.S. telehealth clinics. The data, licensed under CC BY 4.0, includes monthly price, provider details, and coverage information, enabling developers, researchers, and patients to compare real‑world costs without registration or authentication. Updated regularly, the API supports filtering by medication, category, state, and price limits, and is documented with an OpenAPI 3.1 specification and an MCP JSON‑RPC endpoint.
image: https://clearmetabolic.com/og-default.png
jsonld:
- class_count: 2
  name: Clearmetabolic Com Context
  property_count: 28
  slug: clearmetabolic-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at clearmetabolic.com.
  name: ClearMetabolic GLP-1 Cash-Pay Pricing API MCP Server
  slug: clearmetabolic-com-mcp-yml
modified: '2026-12-21'
name: ClearMetabolic GLP-1 Cash-Pay Pricing API
nav: Providers
network: true
overview: 'ClearMetabolic GLP-1 Cash-Pay Pricing API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GLP-1, Pricing, and Healthcare.


  The ClearMetabolic GLP-1 Cash-Pay Pricing API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClearMetabolic GLP-1 Cash-Pay Pricing API''s developer surface includes documentation and 17 more developer resources.'
plans:
- name: ClearMetabolic GLP-1 Cash-Pay Pricing API Plans Pricing
  plan_count: 18
  slug: clearmetabolic-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: ClearMetabolic GLP-1 Cash-Pay Pricing API API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: clearmetabolic-com-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 23.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.12
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 11.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ClearMetabolic GLP-1 Cash-Pay Pricing API Domain Security
  slug: clearmetabolic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-glp1-cash-pay-prices
  slug: clearmetabolic-com-get-prices
  url: https://artifacts.apis.io/clearmetabolic-com/skills/clearmetabolic-com-get-prices.md
slug: clearmetabolic-com
tags:
- Company
- GLP-1
- Pricing
- Healthcare
website: https://clearmetabolic.com/
---
