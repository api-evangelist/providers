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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.formal.ai
  baseurl_source: declared
  description: Formal api API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Formal api API
  slug: api-api
- baseURL: https://api.formal.ai
  baseurl_source: declared
  description: Formal api reference API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Formal api reference API
  slug: api-reference-api
- baseURL: https://api.formal.ai
  baseurl_source: declared
  description: Formal guides API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Formal guides API
  slug: guides-api
artifact_total: 20
common:
- group: design
  href: https://artifacts.apis.io/formal/rules/formal-rules.yml
  title: ''
  type: Spectral
  url: rules/formal-rules.yml
- group: design
  href: https://artifacts.apis.io/formal/json-ld/formal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formal-context.jsonld
- group: design
  href: https://artifacts.apis.io/formal/vocabulary/formal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formal-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/formal/data-model/formal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formal-data-model.yml
- group: operate
  href: https://artifacts.apis.io/formal/changelog/formal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/formal-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.formal.ai/
- group: auth
  href: https://artifacts.apis.io/formal/authentication/formal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formal-authentication.yml
- group: design
  href: https://artifacts.apis.io/formal/conformance/formal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formal/llms/formal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formal-llms.txt
- group: other
  href: https://artifacts.apis.io/formal/a2a/formal-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/formal-a2a.yml
- group: agent
  href: https://artifacts.apis.io/formal/well-known/formal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formal-well-known.yml
- group: other
  href: https://artifacts.apis.io/formal/hosts/formal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formal-hosts.yml
- group: other
  href: https://artifacts.apis.io/formal/vendors/formal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.formal.ai/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.formal.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.formal.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formalco
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.formal.ai/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.formal.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.formal.ai/blog/claude-code-sandbox/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formal.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.formal.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/formal/security/formal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/formal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/formal/security/formal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formal.ai
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.formal.ai/mcp
  - status: 401
    url: https://api.formal.ai/mcp
  - status: 403
    url: https://security.formal.ai/api/mcp
  - status: 200
    url: https://formal.ai
  reason: partner-login
  state: gated
created: '2026-12-16'
description: Formal provides network security for AI agents and enterprises, offering a unified platform that combines privileged access management, secure access service edge, LLM gateway, and MCP gateway. Their solution includes forward and reverse proxies, a central control plane, policy-as-code, and integrations for databases, Kubernetes, SSH, and APIs, enabling least‑privilege enforcement and audit logging across cloud and on‑prem environments.
image: https://www.formal.ai/og-image.png
json_schemas:
- name: GetCoreV1HookserviceGethookResponse
  property_count: 1
  slug: formal-get-core-v1-hookservice-gethook-response
- name: GetCoreV1UserserviceGetuserResponse
  property_count: 1
  slug: formal-get-core-v1-userservice-getuser-response
- name: PostCoreV1HookserviceGethookRequest
  property_count: 0
  slug: formal-post-core-v1-hookservice-gethook-request
- name: PostCoreV1HookserviceGethookResponse
  property_count: 1
  slug: formal-post-core-v1-hookservice-gethook-response
- name: PostCoreV1LogsserviceGetlogRequest
  property_count: 0
  slug: formal-post-core-v1-logsservice-getlog-request
- name: PostCoreV1PoliciesserviceUpdatepolicyRequest
  property_count: 2
  slug: formal-post-core-v1-policiesservice-updatepolicy-request
- name: PostCoreV1ResourceserviceListresourcesRequest
  property_count: 1
  slug: formal-post-core-v1-resourceservice-listresources-request
- name: PostCoreV1UserserviceCreateuserRequest
  property_count: 2
  slug: formal-post-core-v1-userservice-createuser-request
- name: PostCoreV1UserserviceGetuserResponse
  property_count: 1
  slug: formal-post-core-v1-userservice-getuser-response
- name: PostCoreV1UserserviceListusersRequest
  property_count: 1
  slug: formal-post-core-v1-userservice-listusers-request
- name: PostMcpRequest
  property_count: 3
  slug: formal-post-mcp-request
- name: PostV1DatabaseCredsReadonlyResponse
  property_count: 1
  slug: formal-post-v1-database-creds-readonly-response
jsonld:
- class_count: 15
  name: Formal Context
  property_count: 12
  slug: formal-context
layout: provider
modified: '2026-12-16'
name: Formal
nav: Providers
network: true
overview: 'Formal is listed with 3 APIs on the [APIs.io](https://apis.io/) network: api API, api reference API, and guides API. Tagged areas include Network Security, Privileged Access Management, AI Agent Security, Secure Web Gateway, and Policy as Code.


  The Formal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Formal''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, API reference, and 19 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Formal API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: formal-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.62
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 28.5
    developer_ergonomics: 41.9
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 39.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Formal Authentication
  slug: formal-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Formal Domain Security
  slug: formal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Formal Trust Center
  slug: formal-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: formal
tags:
- Network Security
- Privileged Access Management
- AI Agent Security
- Secure Web Gateway
- Policy as Code
- Identity and Access Management
website: https://formal.ai
---
