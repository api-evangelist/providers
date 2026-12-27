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
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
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
    openapi_examples: false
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: UseTested Agentic Access
  operation_count: 5
  slug: usetested-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://usetested.com
  baseurl_source: declared
  description: Free service discovery and reviews
  name: UseTested Directory API
  slug: usetested-com-directory-api
- baseURL: https://usetested.com
  baseurl_source: declared
  description: x402-paid bulk data and provider tools
  name: UseTested Paid API
  slug: usetested-com-paid-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/usetested-com/agentic-access/usetested-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usetested-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usetested-com/plans/usetested-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usetested-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usetested-com/rules/usetested-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usetested-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usetested-com/json-ld/usetested-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usetested-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usetested-com/vocabulary/usetested-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usetested-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usetested-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usetested-com/data-model/usetested-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usetested-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/usetested-com/errors/usetested-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usetested-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usetested-com/conformance/usetested-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usetested-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usetested-com/llms/usetested-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usetested-com-llms.txt
- group: build
  href: https://artifacts.apis.io/usetested-com/mcp/usetested-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/usetested-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usetested-com/mcp/usetested-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usetested-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usetested-com/well-known/usetested-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usetested-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usetested-com/hosts/usetested-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usetested-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usetested-com/vendors/usetested-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usetested-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/usetested-com/security/usetested-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usetested-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usetested.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usetested.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://usetested.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://usetested.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://usetested.com/about
- group: company
  title: ''
  type: Blog
  url: https://usetested.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://usetested.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usetested.com/privacy
created: '2026-11-27'
description: 'usetested-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://usetested.com/og-image.png
jsonld:
- class_count: 1
  name: Usetested Com Context
  property_count: 2
  slug: usetested-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at usetested.com.
  name: UseTested MCP Server
  slug: usetested-com-mcp-yml
modified: '2026-11-27'
name: UseTested
nav: Providers
network: true
overview: 'UseTested publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Directory API and Paid API. Tagged areas include Directory, Testing, Onchain, Agent Services, and Machine Payments.


  The UseTested catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UseTested''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: UseTested Plans Pricing
  plan_count: 7
  slug: usetested-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: UseTested API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: usetested-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.79
      facet: regulatory
      mean: 19.5
      score: 7.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.75
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 45.8
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 38.7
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: UseTested Domain Security
  slug: usetested-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usetested-com
tags:
- Directory
- Testing
- Onchain
- Agent Services
- Machine Payments
website: https://usetested.com/
---
