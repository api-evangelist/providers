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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Agent Planners offers a remote MCP server and REST API for AI‑driven marketing automation. Documentation is at https://www.agentplanners.com/docs. No machine‑readable OpenAPI spec was discovered.
  name: Agent Planners API
  slug: agent-planners-api
- baseURL: https://www.agentplanners.com
  baseurl_source: declared
  description: Agent Planners API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Agent Planners API
  slug: agentplanners-com-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/agentplanners-com/rules/agentplanners-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentplanners-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentplanners-com/json-ld/agentplanners-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentplanners-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentplanners-com/vocabulary/agentplanners-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentplanners-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentplanners-com/data-model/agentplanners-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentplanners-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentplanners-com/conventions/agentplanners-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentplanners-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentplanners-com/conventions/agentplanners-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentplanners-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.agentplanners.com/trust
- group: auth
  title: ''
  type: Security
  url: https://www.agentplanners.com/support
- group: auth
  href: https://artifacts.apis.io/agentplanners-com/authentication/agentplanners-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentplanners-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentplanners-com/conformance/agentplanners-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentplanners-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentplanners-com/llms/agentplanners-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentplanners-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentplanners-com/well-known/agentplanners-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentplanners-com-security.txt
- group: auth
  href: https://artifacts.apis.io/agentplanners-com/well-known/agentplanners-com-agentplanners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentplanners-com-agentplanners-security.txt
- group: agent
  href: https://artifacts.apis.io/agentplanners-com/well-known/agentplanners-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentplanners-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentplanners-com/hosts/agentplanners-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentplanners-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentplanners-com/vendors/agentplanners-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentplanners-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agentplanners.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.agentplanners.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/agentplanners-com/security/agentplanners-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agentplanners-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/agentplanners-com/security/agentplanners-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentplanners-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentplanners-com/security/agentplanners-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentplanners-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentplanners.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.agentplanners.com/docs
coverage:
  checked: '2026-12-20'
  detail: Documentation page loads but no OpenAPI spec was found at common discovery paths.
  evidence:
  - status: 404
    url: https://www.agentplanners.com/openapi.json
  - status: 404
    url: https://www.agentplanners.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Agent Planners provides an AI‑driven marketing automation platform that lets brands and agencies run advertising campaigns across multiple channels using large language model agents. The service offers a remote MCP server for streamable HTTP, OAuth or API‑key access, and a REST API usable from Claude, Cursor, Codex and ChatGPT. It includes features such as goal‑based ad creation, automated optimization, data masking, and integration with platforms like Google Ads, Meta Ads, Shopify and HubSpot. Documentation, pricing, and privacy policies are publicly available on its website.
image: https://www.agentplanners.com/opengraph-image?5f6f3355b71bf5d8
json_schemas:
- name: PostApiV1ProjectsProjectidItemsItemidReportRequest
  property_count: 8
  slug: agentplanners-com-post-api-v1-projects-projectid-items-itemid-report-request
- name: PostApiV1ProjectsProjectidMemoryRequest
  property_count: 5
  slug: agentplanners-com-post-api-v1-projects-projectid-memory-request
- name: PostApiV1ProjectsProjectidNotesRequest
  property_count: 4
  slug: agentplanners-com-post-api-v1-projects-projectid-notes-request
- name: PostApiV1TasksRequest
  property_count: 4
  slug: agentplanners-com-post-api-v1-tasks-request
- name: PostApiV1TasksTaskidMessagesRequest
  property_count: 1
  slug: agentplanners-com-post-api-v1-tasks-taskid-messages-request
- name: PostApiV1TasksTaskidStopRequest
  property_count: 1
  slug: agentplanners-com-post-api-v1-tasks-taskid-stop-request
jsonld:
- class_count: 12
  name: Agentplanners Com Context
  property_count: 27
  slug: agentplanners-com-context
layout: provider
modified: '2026-12-20'
name: Agent Planners
nav: Providers
network: true
overview: 'Agent Planners is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Automation, Advertising, and Agents.


  The Agent Planners catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Planners'' developer surface includes authentication, getting-started guide, API reference, documentation, and 19 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Agent Planners API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: agentplanners-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    base: 30.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.66
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 12.8
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agent Planners Authentication
  slug: agentplanners-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Agent Planners Domain Security
  slug: agentplanners-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Agent Planners Vulnerability Disclosure
  slug: agentplanners-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Agent Planners Trust Center
  slug: agentplanners-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: agentplanners-com
tags:
- Artificial Intelligence
- Marketing
- Automation
- Advertising
- Agents
website: https://agentplanners.com/
---
