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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Sign Simple Agentic Access
  operation_count: 3
  slug: signsimple-app-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://us-central1-signsimple-app.cloudfunctions.net
  baseurl_source: declared
  description: The AgentDocuments API from Sign Simple — 1 operation(s) for agentdocuments.
  name: Sign Simple Agent Documents API
  slug: signsimple-app-agentdocuments-api
- baseURL: https://us-central1-signsimple-app.cloudfunctions.net
  baseurl_source: declared
  description: The AgentSend API from Sign Simple — 1 operation(s) for agentsend.
  name: Sign Simple Agent Send API
  slug: signsimple-app-agentsend-api
- baseURL: https://us-central1-signsimple-app.cloudfunctions.net
  baseurl_source: declared
  description: The AgentStatus API from Sign Simple — 1 operation(s) for agentstatus.
  name: Sign Simple Agent Status API
  slug: signsimple-app-agentstatus-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/signsimple-app/agentic-access/signsimple-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/signsimple-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/signsimple-app/rules/signsimple-app-rules.yml
  title: ''
  type: Spectral
  url: rules/signsimple-app-rules.yml
- group: design
  href: https://artifacts.apis.io/signsimple-app/json-ld/signsimple-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/signsimple-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/signsimple-app/vocabulary/signsimple-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/signsimple-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/signsimple-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/signsimple-app/data-model/signsimple-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/signsimple-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/signsimple-app/errors/signsimple-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/signsimple-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/signsimple-app/conformance/signsimple-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/signsimple-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/signsimple-app/llms/signsimple-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/signsimple-app-llms.txt
- group: other
  href: https://artifacts.apis.io/signsimple-app/a2a/signsimple-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/signsimple-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/signsimple-app/mcp/signsimple-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/signsimple-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/signsimple-app/hosts/signsimple-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signsimple-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signsimple.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signsimple.app/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://signsimple.app/developers
- group: auth
  href: https://artifacts.apis.io/signsimple-app/authentication/signsimple-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/signsimple-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/signsimple-app/security/signsimple-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signsimple-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signsimple.app/
created: '2026-11-24'
description: Sign Simple provides a free, unlimited electronic signature service that lets users upload PDFs, add signature fields, and send documents for signing. The platform offers multi‑party and sequential signing, templates, standing links, bulk sending, automatic reminders, and audit certificates with tamper‑evident hashes. It is legally binding under the ESIGN Act and includes an API and MCP server for AI agents. The service is free forever with no credit‑card required.
json_schemas:
- name: Field
  property_count: 7
  slug: signsimple-app-field
- name: Recipient
  property_count: 2
  slug: signsimple-app-recipient
jsonld:
- class_count: 2
  name: Signsimple App Context
  property_count: 9
  slug: signsimple-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at signsimple.app.
  name: Sign Simple MCP Server
  slug: signsimple-app-mcp-yml
modified: '2026-11-24'
name: Sign Simple
nav: Providers
network: true
overview: 'Sign Simple publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent Documents API, Agent Send API, and Agent Status API. Tagged areas include E-Signature, Free, Software-as-a-Service, and Document Management.


  The Sign Simple catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sign Simple''s developer surface includes API reference, authentication, and 16 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Sign Simple API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: signsimple-app-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.7
    developer_ergonomics: 20.3
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sign Simple Authentication
  slug: signsimple-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Sign Simple Domain Security
  slug: signsimple-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: signsimple-app-send-and-track
  slug: signsimple-app-send-and-track
  url: https://artifacts.apis.io/signsimple-app/skills/signsimple-app-send-and-track.md
slug: signsimple-app
tags:
- E-Signature
- Free
- Software-as-a-Service
- Document Management
website: https://signsimple.app/
---
