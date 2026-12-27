---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 1
  name: Overfit Agentic Access
  operation_count: 91
  slug: overfit-de-agentic-access
  summary_line: 91 operations · 48 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Operations regarding interactions with agents. Includes history, chat, and query functionalities.
  name: Overfit Agent Interaction API
  slug: overfit-de-agent-interaction-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Manage agents. Create, update, delete, or retrieve agent details.
  name: Overfit Agents API
  slug: overfit-de-agents-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Operations regarding the Aithra graphs (get,create). They still occure on graph operations but non-aithra graphs dont appear on this operations.
  name: Overfit Aithra API
  slug: overfit-de-aithra-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: The conversations API from Overfit — 3 operation(s) for conversations.
  name: Overfit Conversations API
  slug: overfit-de-conversations-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Operations regarding feedback. Create, delete, or retrieve feedback details.
  name: Overfit Feedback API
  slug: overfit-de-feedback-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Operations regarding graph configurations. Configs are the /run/ of a graph, they contain the state of the graph and the history of the graph.
  name: Overfit Graph Configs API
  slug: overfit-de-graph-configs-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Operations regarding graph configurations. Includes graph start, graph interaction, and graph configuration functionalities.
  name: Overfit Graphs API
  slug: overfit-de-graphs-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Manage insights. Create, update, delete, or retrieve insight details.
  name: Overfit Insights API
  slug: overfit-de-insights-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: The letter-v2 API from Overfit — 17 operation(s) for letter-v2.
  name: Overfit Letter V2 API
  slug: overfit-de-letter-v2-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: The models API from Overfit — 1 operation(s) for models.
  name: Overfit Models API
  slug: overfit-de-models-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Interaction with the question answering system. Includes question answering and question generation functionalities.
  name: Overfit Questions API
  slug: overfit-de-questions-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Manage sources. Create, update, delete, or retrieve source details. Sources can only be created in the context of an insight.
  name: Overfit Sources API
  slug: overfit-de-sources-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: The system API from Overfit — 1 operation(s) for system.
  name: Overfit System API
  slug: overfit-de-system-api
- baseURL: https://api.overfit.de
  baseurl_source: declared
  description: Manage tools. Create, update, delete, or retrieve tool details. Tools are used to create agents.
  name: Overfit Tools API
  slug: overfit-de-tools-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/overfit-de/capabilities/overfit-de-capability-edges.yml
  title: Overfit Business Capability Map
  type: CapabilityMap
  url: capabilities/overfit-de-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/overfit-de/agentic-access/overfit-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/overfit-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/overfit-de/rules/overfit-de-rules.yml
  title: ''
  type: Spectral
  url: rules/overfit-de-rules.yml
- group: design
  href: https://artifacts.apis.io/overfit-de/json-ld/overfit-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/overfit-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/overfit-de/vocabulary/overfit-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/overfit-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/overfit-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/overfit-de/data-model/overfit-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overfit-de-data-model.yml
- group: design
  href: https://artifacts.apis.io/overfit-de/errors/overfit-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overfit-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overfit-de/conformance/overfit-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overfit-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/overfit-de/llms/overfit-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overfit-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/overfit-de/mcp/overfit-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/overfit-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/overfit-de/hosts/overfit-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/overfit-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/overfit-de/authentication/overfit-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overfit-de-authentication.yml
- group: auth
  href: https://artifacts.apis.io/overfit-de/security/overfit-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overfit-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://overfit.de/
- group: company
  title: ''
  type: Blog
  url: https://www.overfit.de/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.overfit.de/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.overfit.de/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.overfit.de/datenschutz
- group: operate
  title: ''
  type: Support
  url: https://www.overfit.de/contact
created: '2026-11-20'
description: Overfit provides edge AI solutions for industrial and enterprise environments, offering secure, on‑premise machine learning orchestration, data integration from PLCs and sensors, and customizable AI agents. Their platform emphasizes data sovereignty with German‑hosted infrastructure, no cloud dependency, and tools for knowledge transfer, predictive maintenance, and real‑time translation. Overfit targets manufacturers, utilities, and public sector clients seeking compliant, privacy‑preserving AI deployments.
image: https://www.overfit.de/home/og.jpg
json_schemas:
- name: AgentCreate
  property_count: 7
  slug: overfit-de-agent-create
- name: AgentResponse
  property_count: 13
  slug: overfit-de-agent-response
- name: Agent
  property_count: 11
  slug: overfit-de-agent
- name: GraphCreate
  property_count: 7
  slug: overfit-de-graph-create
- name: LetterSchema
  property_count: 22
  slug: overfit-de-letter-schema
- name: Question
  property_count: 12
  slug: overfit-de-question
jsonld:
- class_count: 120
  name: Overfit De Context
  property_count: 216
  slug: overfit-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.overfit.de.
  name: Overfit MCP Server
  slug: overfit-de-mcp-yml
modified: '2026-11-20'
name: Overfit
nav: Providers
network: true
overview: 'Overfit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Agent Interaction API, Agents API, Aithra API, and 11 more. Tagged areas include Artificial Intelligence, Edge Computing, Industrial Automation, Data Sovereignty, and German.


  The Overfit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Overfit''s developer surface includes authentication, engineering blog, documentation, support, and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Overfit API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 10
  slug: overfit-de-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.42
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Overfit Authentication
  slug: overfit-de-authentication
  summary_line: apiKey/openIdConnect · 2 schemes
- kind: domain-security
  name: Overfit Domain Security
  slug: overfit-de-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: overfit-de-create-and-share-insight
  slug: overfit-de-create-and-share-insight
  url: https://artifacts.apis.io/overfit-de/skills/overfit-de-create-and-share-insight.md
- name: overfit-de-manage-agent
  slug: overfit-de-manage-agent
  url: https://artifacts.apis.io/overfit-de/skills/overfit-de-manage-agent.md
- name: overfit-de-manage-sources
  slug: overfit-de-manage-sources
  url: https://artifacts.apis.io/overfit-de/skills/overfit-de-manage-sources.md
- name: overfit-de-send-message
  slug: overfit-de-send-message
  url: https://artifacts.apis.io/overfit-de/skills/overfit-de-send-message.md
- name: overfit-de-tool-crud
  slug: overfit-de-tool-crud
  url: https://artifacts.apis.io/overfit-de/skills/overfit-de-tool-crud.md
slug: overfit-de
tags:
- Artificial Intelligence
- Edge Computing
- Industrial Automation
- Data Sovereignty
- German
website: https://overfit.de/
---
