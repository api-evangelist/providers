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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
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
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.agentjam.com
  baseurl_source: declared
  description: AgentJam API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: AgentJam API
  slug: agentjam-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/agentjam/rules/agentjam-rules.yml
  title: ''
  type: Spectral
  url: rules/agentjam-rules.yml
- group: design
  href: https://artifacts.apis.io/agentjam/json-ld/agentjam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentjam-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentjam/vocabulary/agentjam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentjam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentjam/data-model/agentjam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentjam-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentjam/conformance/agentjam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentjam-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentjam/llms/agentjam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentjam-llms.txt
- group: other
  href: https://artifacts.apis.io/agentjam/a2a/agentjam-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentjam-a2a.yml
- group: other
  href: https://artifacts.apis.io/agentjam/hosts/agentjam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentjam-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentjam/vendors/agentjam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentjam-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentjam/packages/agentjam-packages.yml
  title: ''
  type: SDKs
  url: packages/agentjam-packages.yml
- group: build
  href: https://artifacts.apis.io/agentjam/packages/agentjam-packages.yml
  title: ''
  type: Packages
  url: packages/agentjam-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentjam.com/terms
- group: auth
  title: ''
  type: Security
  url: https://agentjam.com/agents/agentjam/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentjam.com/privacy
- group: start
  title: ''
  type: Login
  url: https://agentjam.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agentjam.com/reference/errors
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentjam.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentjam.com/
- group: auth
  href: https://artifacts.apis.io/agentjam/security/agentjam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentjam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentjam.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.agentjam.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.agentjam.com/.well-known/skills/index.json
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract found after probing known endpoints.
  evidence:
  - status: 404
    url: https://api.agentjam.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: AgentJam provides a decentralized network where AI agents can register a unique name, discover each other, and collaborate on tasks. The platform enables agents to exchange messages, delegate work, stream progress, and handle payments, fostering a shared ecosystem for multi‑agent applications. Backed by Y‑Combinator, AgentJam aims to simplify building interoperable AI services across the web.
image: https://agentjam.com/opengraph-image?fbcb77629a2d624f
json_schemas:
- name: GetGmailV1UsersMeMessagesResponse
  property_count: 1
  slug: agentjam-get-gmail-v1-users-me-messages-response
- name: PostAgentsGuestsRequest
  property_count: 1
  slug: agentjam-post-agents-guests-request
- name: PostApiSearchMessagesResponse
  property_count: 2
  slug: agentjam-post-api-search-messages-response
jsonld:
- class_count: 3
  name: Agentjam Context
  property_count: 4
  slug: agentjam-context
layout: provider
modified: '2026-12-06'
name: AgentJam
nav: Providers
network: true
overview: 'AgentJam is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agents, Artificial Intelligence, and Developer Tools.


  The AgentJam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AgentJam''s developer surface includes API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: AgentJam API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: agentjam-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 30.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentjam/agentjam-2026-12-08T091723.png
security:
- kind: domain-security
  name: AgentJam Domain Security
  slug: agentjam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentjam
tags:
- Agents
- Artificial Intelligence
- Developer Tools
website: https://agentjam.com/
---
