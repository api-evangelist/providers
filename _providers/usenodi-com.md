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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nodi AI Agentic Access
  operation_count: 2
  slug: usenodi-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.usenodi.com
  baseurl_source: declared
  description: The A2a API from Nodi AI — 1 operation(s) for a2a.
  name: Nodi AI A2a API
  slug: usenodi-com-a2a-api
- baseURL: https://www.usenodi.com
  baseurl_source: declared
  description: The Mcp API from Nodi AI — 1 operation(s) for mcp.
  name: Nodi AI MCP API
  slug: usenodi-com-mcp-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/usenodi-com/capabilities/usenodi-com-capability-edges.yml
  title: Nodi AI Business Capability Map
  type: CapabilityMap
  url: capabilities/usenodi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usenodi-com/agentic-access/usenodi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usenodi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usenodi-com/plans/usenodi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usenodi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usenodi-com/rules/usenodi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usenodi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usenodi-com/json-ld/usenodi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usenodi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usenodi-com/vocabulary/usenodi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usenodi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usenodi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usenodi-com/data-model/usenodi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usenodi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/usenodi-com/errors/usenodi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usenodi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usenodi-com/conformance/usenodi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usenodi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usenodi-com/llms/usenodi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usenodi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/usenodi-com/a2a/usenodi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/usenodi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/usenodi-com/mcp/usenodi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/usenodi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usenodi-com/mcp/usenodi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usenodi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usenodi-com/well-known/usenodi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usenodi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usenodi-com/hosts/usenodi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usenodi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usenodi-com/vendors/usenodi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usenodi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usenodi.com/terms-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.usenodi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usenodi.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.usenodi.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.usenodi.com/blog
- group: auth
  href: https://artifacts.apis.io/usenodi-com/security/usenodi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usenodi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usenodi-com/security/usenodi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usenodi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usenodi.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.usenodi.com/agents.md
created: '2026-11-22'
description: Nodi AI provides Nodi Commerce, an AI employee platform for e‑commerce and service businesses. Built in Dhaka, the solution automates customer interactions, order taking, payments and inventory sync across channels like Instagram, WhatsApp and web stores. Over 300 tech teams use Nodi to handle millions of conversations, reduce manual workload and scale sales without hiring additional staff. The company offers flexible pricing plans and a suite of AI‑driven tools for sales, CRM, lead scoring and booking.
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: usenodi-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: usenodi-com-json-rpc-response
jsonld:
- class_count: 2
  name: Usenodi Com Context
  property_count: 6
  slug: usenodi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.usenodi.com.
  name: Nodi AI MCP Server
  slug: usenodi-com-mcp-yml
modified: '2026-11-22'
name: Nodi AI
nav: Providers
network: true
overview: 'Nodi AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: A2a API and MCP API. Tagged areas include Company, Artificial Intelligence, E-Commerce, Automation, and Chatbots.


  The Nodi AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nodi AI''s developer surface includes engineering blog, documentation, and 24 more developer resources.'
plans:
- name: Nodi AI Plans Pricing
  plan_count: 4
  slug: usenodi-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Nodi AI API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: usenodi-com-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 17.9
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.99
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 13.4
    discoverability: 90.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Nodi AI Domain Security
  slug: usenodi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nodi AI Vulnerability Disclosure
  slug: usenodi-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: calculate-uae-vat
  slug: usenodi-com-calculate_uae_vat
  url: https://artifacts.apis.io/usenodi-com/skills/usenodi-com-calculate_uae_vat.md
slug: usenodi-com
tags:
- Company
- Artificial Intelligence
- E-Commerce
- Automation
- Chatbots
website: https://www.usenodi.com
---
