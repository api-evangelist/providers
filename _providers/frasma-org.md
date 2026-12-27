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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Frasma Agentic Access
  operation_count: 7
  slug: frasma-org-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://www.frasma.org
  baseurl_source: declared
  description: The Chat API from Frasma — 1 operation(s) for chat.
  name: Frasma Chat API
  slug: frasma-org-chat-api
- baseURL: https://www.frasma.org
  baseurl_source: declared
  description: The Conversations API from Frasma — 1 operation(s) for conversations.
  name: Frasma Conversations API
  slug: frasma-org-conversations-api
- baseURL: https://www.frasma.org
  baseurl_source: declared
  description: The Mcp API from Frasma — 1 operation(s) for mcp.
  name: Frasma MCP API
  slug: frasma-org-mcp-api
- baseURL: https://www.frasma.org
  baseurl_source: declared
  description: The Request Process Assessment API from Frasma — 1 operation(s) for request process assessment.
  name: Frasma Request Process Assessment API
  slug: frasma-org-request-process-assessment-api
- baseURL: https://www.frasma.org
  baseurl_source: declared
  description: The Status API from Frasma — 1 operation(s) for status.
  name: Frasma Status API
  slug: frasma-org-status-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/frasma-org/capabilities/frasma-org-capability-edges.yml
  title: Frasma Business Capability Map
  type: CapabilityMap
  url: capabilities/frasma-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/frasma-org/agentic-access/frasma-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frasma-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/frasma-org/rules/frasma-org-rules.yml
  title: ''
  type: Spectral
  url: rules/frasma-org-rules.yml
- group: design
  href: https://artifacts.apis.io/frasma-org/json-ld/frasma-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frasma-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/frasma-org/vocabulary/frasma-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frasma-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/frasma-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frasma-org/data-model/frasma-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frasma-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/frasma-org/errors/frasma-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frasma-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/frasma-org/conformance/frasma-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frasma-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frasma-org/llms/frasma-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frasma-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/frasma-org/mcp/frasma-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/frasma-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/frasma-org/well-known/frasma-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frasma-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/frasma-org/hosts/frasma-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frasma-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/frasma-org/vendors/frasma-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frasma-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.frasma.org/terms
- group: operate
  title: ''
  type: Support
  url: https://app.frasma.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frasma.org/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/francemazzi
- group: docs
  title: ''
  type: Documentation
  url: https://app.frasma.org/docs
- group: company
  title: ''
  type: Blog
  url: https://www.frasma.org/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://app.frasma.org/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/frasma-org/security/frasma-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frasma-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frasma.org/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://frasma.org/.well-known/agent-skills/index.json
created: '2026-11-08'
description: Frasma is an Italian company that automates business processes and document workflows for small and medium-sized manufacturing and agri-food enterprises. It integrates email, PDF, Excel and ERP systems, providing human‑in‑the‑loop validation while preserving existing software. The platform offers services such as automated delivery notes to ERP, HACCP and quality procedures, and custom operational applications, all without replacing the current management system.
image: https://www.frasma.org/og-share.png
json_schemas:
- name: ChatRequest
  property_count: 5
  slug: frasma-org-chat-request
- name: ChatResponse
  property_count: 2
  slug: frasma-org-chat-response
- name: ConversationResponse
  property_count: 2
  slug: frasma-org-conversation-response
- name: ProcessAssessmentRequest
  property_count: 10
  slug: frasma-org-process-assessment-request
- name: StatusResponse
  property_count: 5
  slug: frasma-org-status-response
- name: TimeoutResponse
  property_count: 3
  slug: frasma-org-timeout-response
jsonld:
- class_count: 10
  name: Frasma Org Context
  property_count: 22
  slug: frasma-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.frasma.org.
  name: Frasma MCP Server
  slug: frasma-org-mcp-yml
modified: '2026-11-08'
name: Frasma
nav: Providers
network: true
overview: 'Frasma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Chat API, Conversations API, MCP API, and 2 more. Tagged areas include Automation, Document Management, ERP Integration, Italian SME, and Business Process.


  The Frasma catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Frasma''s developer surface includes support, documentation, engineering blog, getting-started guide, and 20 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Frasma API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: frasma-org-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 36.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/frasma-org/frasma-org-2026-12-08T210721.png
security:
- kind: domain-security
  name: Frasma Domain Security
  slug: frasma-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: frasma-org-send-chat-and-retrieve-conversation
  slug: frasma-org-send-chat-and-retrieve-conversation
  url: https://artifacts.apis.io/frasma-org/skills/frasma-org-send-chat-and-retrieve-conversation.md
slug: frasma-org
tags:
- Automation
- Document Management
- ERP Integration
- Italian SME
- Business Process
website: https://frasma.org/
---
