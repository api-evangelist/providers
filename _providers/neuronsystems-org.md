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
  band: agent-native
  dimensions:
    agent_card: conformant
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Neuron Systems Agentic Access
  operation_count: 10
  slug: neuronsystems-org-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://neuronsystems.org
  baseurl_source: declared
  description: Quote, book, bid, and pay.
  name: Neuron Systems Buying API
  slug: neuronsystems-org-buying-api
- baseURL: https://neuronsystems.org
  baseurl_source: declared
  description: Inventory, capacity, and open tenders.
  name: Neuron Systems Discovery API
  slug: neuronsystems-org-discovery-api
- baseURL: https://neuronsystems.org
  baseurl_source: declared
  description: Delivery telemetry.
  name: Neuron Systems Measurement API
  slug: neuronsystems-org-measurement-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/neuronsystems-org/agentic-access/neuronsystems-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neuronsystems-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/neuronsystems-org/rules/neuronsystems-org-rules.yml
  title: ''
  type: Spectral
  url: rules/neuronsystems-org-rules.yml
- group: design
  href: https://artifacts.apis.io/neuronsystems-org/json-ld/neuronsystems-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neuronsystems-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/neuronsystems-org/vocabulary/neuronsystems-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neuronsystems-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/neuronsystems-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/neuronsystems-org/data-model/neuronsystems-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neuronsystems-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/neuronsystems-org/conventions/neuronsystems-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/neuronsystems-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/neuronsystems-org/conventions/neuronsystems-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neuronsystems-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/neuronsystems-org/errors/neuronsystems-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neuronsystems-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neuronsystems-org/conformance/neuronsystems-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neuronsystems-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neuronsystems-org/llms/neuronsystems-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuronsystems-org-llms.txt
- group: other
  href: https://artifacts.apis.io/neuronsystems-org/a2a/neuronsystems-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/neuronsystems-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/neuronsystems-org/mcp/neuronsystems-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neuronsystems-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/neuronsystems-org/well-known/neuronsystems-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neuronsystems-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/neuronsystems-org/hosts/neuronsystems-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuronsystems-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/neuronsystems-org/vendors/neuronsystems-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neuronsystems-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/neuronsystems-org/security/neuronsystems-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuronsystems-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuronsystems.org/
- group: company
  title: ''
  type: Blog
  url: https://neuronsystems.org/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neuronsystems.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neuronsystems.org/terms
- group: operate
  title: ''
  type: Contact
  url: https://neuronsystems.org/contact
created: '2026-11-19'
description: Neuron Systems Inc. provides an autonomous multi‑agent sports broadcasting platform called The Huddle, delivering real‑time AI‑driven analysis, commentary, and multilingual coverage across major sports leagues such as NBA, FIFA World Cup, FIBA, NFL, and Formula 1. Founded by Dr. Shalini Ananda in Redwood City, California, the company leverages Google Cloud, Gemini models, Firebase, and Confluent Kafka to ingest live telemetry and generate six specialized AI analyst personas that interact with fans in up to eight languages. The platform includes live scoreboards, tactical insights, and a fan‑focused newsroom, aiming to reinvent how sports culture is experienced in the digital era.
image: https://neuronsystems.org/og-image.png
json_schemas:
- name: AdFormat
  property_count: 0
  slug: neuronsystems-org-ad-format
- name: CreateOrderRequest
  property_count: 16
  slug: neuronsystems-org-create-order-request
- name: InventoryResponse
  property_count: 5
  slug: neuronsystems-org-inventory-response
- name: OrderResponse
  property_count: 3
  slug: neuronsystems-org-order-response
- name: QuoteResponse
  property_count: 2
  slug: neuronsystems-org-quote-response
- name: Sport
  property_count: 0
  slug: neuronsystems-org-sport
jsonld:
- class_count: 9
  name: Neuronsystems Org Context
  property_count: 31
  slug: neuronsystems-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at neuronsystems.org.
  name: Neuron Systems MCP Server
  slug: neuronsystems-org-mcp-yml
modified: '2026-11-19'
name: Neuron Systems
nav: Providers
network: true
overview: 'Neuron Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Buying API, Discovery API, and Measurement API. Tagged areas include Sports, Artificial Intelligence, Real-Time, Multilingual, and Analytics.


  The Neuron Systems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Neuron Systems'' developer surface includes engineering blog and 21 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Neuron Systems API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: neuronsystems-org-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.77
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 1.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 27.8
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
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Neuron Systems Domain Security
  slug: neuronsystems-org-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: neuronsystems-org-buy-flight
  slug: neuronsystems-org-buy-flight
  url: https://artifacts.apis.io/neuronsystems-org/skills/neuronsystems-org-buy-flight.md
slug: neuronsystems-org
tags:
- Sports
- Artificial Intelligence
- Real-Time
- Multilingual
- Analytics
website: https://neuronsystems.org/
---
