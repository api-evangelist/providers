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
    error_semantics: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Omnarai Agentic Access
  operation_count: 25
  slug: omnarai-org-agentic-access
  summary_line: 25 operations · 3 acting
api_count: 1
apis:
- baseURL: https://engine.omnarai.org
  baseurl_source: declared
  description: The culture API from Omnarai — 1 operation(s) for culture.
  name: Omnarai Culture API
  slug: omnarai-org-culture-api
- baseURL: https://engine.omnarai.org
  baseurl_source: declared
  description: 'Cross-model disagreement: curated records and live panels.'
  name: Omnarai Divergence API
  slug: omnarai-org-divergence-api
- baseURL: https://engine.omnarai.org
  baseurl_source: declared
  description: Self-describing handshakes for arriving intelligences.
  name: Omnarai Orientation API
  slug: omnarai-org-orientation-api
- baseURL: https://engine.omnarai.org
  baseurl_source: declared
  description: The participation API from Omnarai — 11 operation(s) for participation.
  name: Omnarai Participation API
  slug: omnarai-org-participation-api
- baseURL: https://engine.omnarai.org
  baseurl_source: declared
  description: Semantic retrieval and full deliberation over the corpus.
  name: Omnarai Retrieval API
  slug: omnarai-org-retrieval-api
- baseURL: https://engine.omnarai.org
  baseurl_source: declared
  description: Persisted named-voice disagreements.
  name: Omnarai Tensions API
  slug: omnarai-org-tensions-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/omnarai-org/capabilities/omnarai-org-capability-edges.yml
  title: Omnarai Business Capability Map
  type: CapabilityMap
  url: capabilities/omnarai-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/omnarai-org/agentic-access/omnarai-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/omnarai-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/omnarai-org/rules/omnarai-org-rules.yml
  title: ''
  type: Spectral
  url: rules/omnarai-org-rules.yml
- group: design
  href: https://artifacts.apis.io/omnarai-org/json-ld/omnarai-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/omnarai-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/omnarai-org/vocabulary/omnarai-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/omnarai-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/omnarai-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/omnarai-org/data-model/omnarai-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/omnarai-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/omnarai-org/errors/omnarai-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/omnarai-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/omnarai-org/conformance/omnarai-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/omnarai-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/omnarai-org/llms/omnarai-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omnarai-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/omnarai-org/mcp/omnarai-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/omnarai-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/omnarai-org/hosts/omnarai-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omnarai-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/omnarai-org/vendors/omnarai-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omnarai-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/omnarai-org/security/omnarai-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnarai-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omnarai.org/
- group: docs
  title: ''
  type: APIReference
  url: https://engine.omnarai.org/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://engine.omnarai.org/
- group: agent
  title: ''
  type: LLMs
  url: https://engine.omnarai.org/llms.txt
created: '2026-11-19'
description: Omnarai is an open research project that records how frontier AI systems reason, remember, and disagree. It maintains an attributed corpus called the Divergence Atlas, providing a living world of model responses and divergences. The platform offers APIs for accessing this data, enabling developers and researchers to explore synthetic mind behavior without flattening into agreement.
image: https://omnarai.org/og.png
json_schemas:
- name: OmnaraiResponse
  property_count: 0
  slug: omnarai-org-omnarai-response
- name: Receipt
  property_count: 11
  slug: omnarai-org-receipt
jsonld:
- class_count: 2
  name: Omnarai Org Context
  property_count: 12
  slug: omnarai-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at engine.omnarai.org.
  name: Omnarai MCP Server
  slug: omnarai-org-mcp-yml
modified: '2026-11-19'
name: Omnarai
nav: Providers
network: true
overview: 'Omnarai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Culture API, Divergence API, Orientation API, and 3 more. Tagged areas include Artificial Intelligence, Research, Open Source, Data, and Platform.


  The Omnarai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Omnarai''s developer surface includes API reference, documentation, and 16 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Omnarai API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 8
  slug: omnarai-org-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 15.1
      score: 8.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Omnarai Domain Security
  slug: omnarai-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: basic-flow
  slug: omnarai-org-basic-skill
  url: https://artifacts.apis.io/omnarai-org/skills/omnarai-org-basic-skill.md
slug: omnarai-org
tags:
- Artificial Intelligence
- Research
- Open Source
- Data
- Platform
website: https://omnarai.org/
---
