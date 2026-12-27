---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ukintel.uk Agentic Access
  operation_count: 11
  slug: ukintel-uk-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.ukintel.uk
  baseurl_source: declared
  description: The free API from ukintel.uk, for free.
  name: ukintel.uk Free API
  slug: ukintel-uk-free-api
- baseURL: https://api.ukintel.uk
  baseurl_source: declared
  description: The wing-1 API from ukintel.uk, for wing-1.
  name: ukintel.uk Wing 1 API
  slug: ukintel-uk-wing-1-api
- baseURL: https://api.ukintel.uk
  baseurl_source: declared
  description: The wing-3 API from ukintel.uk, for wing-3.
  name: ukintel.uk Wing 3 API
  slug: ukintel-uk-wing-3-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/ukintel-uk/capabilities/ukintel-uk-capability-edges.yml
  title: ukintel.uk Business Capability Map
  type: CapabilityMap
  url: capabilities/ukintel-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ukintel-uk/agentic-access/ukintel-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ukintel-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ukintel-uk/rules/ukintel-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/ukintel-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/ukintel-uk/json-ld/ukintel-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ukintel-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/ukintel-uk/vocabulary/ukintel-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ukintel-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ukintel-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ukintel-uk/data-model/ukintel-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ukintel-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/ukintel-uk/errors/ukintel-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ukintel-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ukintel-uk/conformance/ukintel-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ukintel-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ukintel-uk/llms/ukintel-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ukintel-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/ukintel-uk/a2a/ukintel-uk-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ukintel-uk-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ukintel-uk/mcp/ukintel-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ukintel-uk-mcp.yml
- group: other
  href: https://artifacts.apis.io/ukintel-uk/hosts/ukintel-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ukintel-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/ukintel-uk/vendors/ukintel-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ukintel-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ukintel-uk/security/ukintel-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukintel-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ukintel.uk/
created: '2026-11-27'
description: ukintel.uk provides pay-per-call UK intelligence for AI agents, delivering clean JSON data on company legitimacy, FCA status, and grant eligibility. It offers searchable endpoints for UK company profiles, verdicts, and funding opportunities, all without signup or API keys, using a simple payment model.
json_schemas:
- name: Envelope
  property_count: 9
  slug: ukintel-uk-envelope
jsonld:
- class_count: 4
  name: Ukintel Uk Context
  property_count: 18
  slug: ukintel-uk-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ukintel.uk.
  name: ukintel.uk MCP Server
  slug: ukintel-uk-mcp-yml
modified: '2026-11-27'
name: ukintel.uk
nav: Providers
network: true
overview: 'ukintel.uk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Free API, Wing 1 API, and Wing 3 API. Tagged areas include Grant Eligibility, Pay-per-call, and UK Intelligence.


  The ukintel.uk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: ukintel.uk API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: ukintel-uk-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.01
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.2
    catalog_earned_first_party: 0.0
    catalog_gap: 65.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 1.7
    discoverability: 63.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ukintel.uk Domain Security
  slug: ukintel-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ukintel-uk-match-grants
  slug: ukintel-uk-match-grants
  url: https://artifacts.apis.io/ukintel-uk/skills/ukintel-uk-match-grants.md
slug: ukintel-uk
tags:
- Grant Eligibility
- Pay-per-call
- UK Intelligence
website: https://ukintel.uk/
---
