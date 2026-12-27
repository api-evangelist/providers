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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: RestaurantDoctorAI Agentic Access
  operation_count: 43
  slug: restaurantdoctorai-com-agentic-access
  summary_line: 43 operations · 18 acting
api_count: 1
apis:
- baseURL: https://restaurantdoctorai.com
  baseurl_source: declared
  description: The Tools API from RestaurantDoctorAI — 22 operation(s) for tools.
  name: RestaurantDoctorAI Tools API
  slug: restaurantdoctorai-com-tools-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/restaurantdoctorai-com/capabilities/restaurantdoctorai-com-capability-edges.yml
  title: RestaurantDoctorAI Business Capability Map
  type: CapabilityMap
  url: capabilities/restaurantdoctorai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/restaurantdoctorai-com/agentic-access/restaurantdoctorai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restaurantdoctorai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/restaurantdoctorai-com/plans/restaurantdoctorai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restaurantdoctorai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/restaurantdoctorai-com/rules/restaurantdoctorai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/restaurantdoctorai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/restaurantdoctorai-com/json-ld/restaurantdoctorai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/restaurantdoctorai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/restaurantdoctorai-com/vocabulary/restaurantdoctorai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/restaurantdoctorai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/restaurantdoctorai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/restaurantdoctorai-com/data-model/restaurantdoctorai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/restaurantdoctorai-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://restaurantdoctorai.com/support#security
- group: design
  href: https://artifacts.apis.io/restaurantdoctorai-com/errors/restaurantdoctorai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/restaurantdoctorai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/restaurantdoctorai-com/conformance/restaurantdoctorai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/restaurantdoctorai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/restaurantdoctorai-com/llms/restaurantdoctorai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/restaurantdoctorai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/restaurantdoctorai-com/a2a/restaurantdoctorai-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/restaurantdoctorai-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/restaurantdoctorai-com/mcp/restaurantdoctorai-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/restaurantdoctorai-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/restaurantdoctorai-com/mcp/restaurantdoctorai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/restaurantdoctorai-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/restaurantdoctorai-com/well-known/restaurantdoctorai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/restaurantdoctorai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/restaurantdoctorai-com/well-known/restaurantdoctorai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/restaurantdoctorai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/restaurantdoctorai-com/hosts/restaurantdoctorai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/restaurantdoctorai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/restaurantdoctorai-com/vendors/restaurantdoctorai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/restaurantdoctorai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://restaurantdoctorai.com/terms
- group: operate
  title: ''
  type: Support
  url: https://restaurantdoctorai.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://restaurantdoctorai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://restaurantdoctorai.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://restaurantdoctorai.com/guides
- group: company
  title: ''
  type: Blog
  url: https://restaurantdoctorai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://restaurantdoctorai.com/phone-ordering/setup
- group: docs
  title: ''
  type: APIReference
  url: https://restaurantdoctorai.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/restaurantdoctorai-com/security/restaurantdoctorai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/restaurantdoctorai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/restaurantdoctorai-com/security/restaurantdoctorai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restaurantdoctorai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://restaurantdoctorai.com/
created: '2026-11-23'
description: RestaurantDoctorAI offers an AI platform for restaurants in the United States to identify where money is being lost and prioritize fixes. It provides a free 12‑question check that returns a grade and costliest issue, and paid reports ($9.99 or $19.99) with dollar estimates, a 30‑day roadmap, and tracking worksheets. The service does not require POS, bank, or account logins and targets owners and managers seeking to improve labor, food, waste, and revenue performance.
image: https://restaurantdoctorai.com/opengraph-image?70864f4a45df7923
json_schemas:
- name: ToolDescription
  property_count: 6
  slug: restaurantdoctorai-com-tool-description
- name: ToolList
  property_count: 4
  slug: restaurantdoctorai-com-tool-list
- name: ToolResult
  property_count: 3
  slug: restaurantdoctorai-com-tool-result
jsonld:
- class_count: 4
  name: Restaurantdoctorai Com Context
  property_count: 15
  slug: restaurantdoctorai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at restaurantdoctorai.com.
  name: RestaurantDoctorAI MCP Server
  slug: restaurantdoctorai-com-mcp-yml
modified: '2026-11-23'
name: RestaurantDoctorAI
nav: Providers
network: true
overview: 'RestaurantDoctorAI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tools API. Tagged areas include Artificial Intelligence and Delivery app fees.


  The RestaurantDoctorAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RestaurantDoctorAI''s developer surface includes support, pricing, documentation, engineering blog, getting-started guide, API reference, and 24 more developer resources.'
plans:
- name: RestaurantDoctorAI Plans Pricing
  plan_count: 12
  slug: restaurantdoctorai-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: RestaurantDoctorAI API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: restaurantdoctorai-com-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.97
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 36.6
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: RestaurantDoctorAI Domain Security
  slug: restaurantdoctorai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RestaurantDoctorAI Vulnerability Disclosure
  slug: restaurantdoctorai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: restaurantdoctorai-com-run-free-profit-check
  slug: restaurantdoctorai-com-run-free-profit-check
  url: https://artifacts.apis.io/restaurantdoctorai-com/skills/restaurantdoctorai-com-run-free-profit-check.md
slug: restaurantdoctorai-com
tags:
- Artificial Intelligence
- Delivery app fees
website: https://restaurantdoctorai.com/
---
