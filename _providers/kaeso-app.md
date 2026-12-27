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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 197
  human_in_the_loop: 29
  name: Kaeso Agentic Access
  operation_count: 322
  slug: kaeso-app-agentic-access
  summary_line: 322 operations · 197 acting · 29 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: Agents connected through the MCP server, their rights and policies
  name: Kaeso Agents API
  slug: kaeso-app-agents-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: Sign-in and sessions
  name: Kaeso Auth API
  slug: kaeso-app-auth-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: Instance administration (instance admins only)
  name: Kaeso Instance API
  slug: kaeso-app-instance-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: Request logs, retention and storage
  name: Kaeso Logs API
  slug: kaeso-app-logs-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: The signed-in user's own account
  name: Kaeso Me API
  slug: kaeso-app-me-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: Model catalogues and aliases
  name: Kaeso Models API
  slug: kaeso-app-models-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: Organizations
  name: Kaeso Orgs API
  slug: kaeso-app-orgs-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: Projects
  name: Kaeso Projects API
  slug: kaeso-app-projects-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: 'The exact-match response cache: who may use it, how long replies are kept, clearing'
  name: Kaeso Response Cache API
  slug: kaeso-app-response-cache-api
- baseURL: https://api.kaeso.app
  baseurl_source: declared
  description: 'Responses kept at providers for `previous_response_id`: who may keep them'
  name: Kaeso Stored Responses API
  slug: kaeso-app-stored-responses-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/kaeso-app/capabilities/kaeso-app-capability-edges.yml
  title: Kaeso Business Capability Map
  type: CapabilityMap
  url: capabilities/kaeso-app-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/kaeso-app/well-known/kaeso-app-kaeso-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kaeso-app-kaeso-security.txt
- group: agent
  href: https://artifacts.apis.io/kaeso-app/well-known/kaeso-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaeso-app-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://kaeso.app
- group: agent
  href: https://artifacts.apis.io/kaeso-app/agentic-access/kaeso-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kaeso-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kaeso-app/rules/kaeso-app-rules.yml
  title: ''
  type: Spectral
  url: rules/kaeso-app-rules.yml
- group: design
  href: https://artifacts.apis.io/kaeso-app/json-ld/kaeso-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kaeso-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/kaeso-app/vocabulary/kaeso-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kaeso-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kaeso-app/data-model/kaeso-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kaeso-app-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/logicplanes/kaeso/security/policy
- group: design
  href: https://artifacts.apis.io/kaeso-app/errors/kaeso-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaeso-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kaeso-app/conformance/kaeso-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaeso-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/kaeso-app/hosts/kaeso-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaeso-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaeso-app/vendors/kaeso-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaeso-app-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kaeso.app/datenschutz
- group: operate
  title: ''
  type: ChangeLog
  url: https://kaeso.app/changelog
- group: auth
  href: https://artifacts.apis.io/kaeso-app/authentication/kaeso-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaeso-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kaeso-app/security/kaeso-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kaeso-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kaeso-app/security/kaeso-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaeso-app-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/logicplanes/kaeso
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kaeso.app
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kaeso.app/.well-known/agent-skills/index.json
created: '2026-11-16'
description: Kaeso is an open-source, self‑hosted AI gateway written in Rust. It implements APIs compatible with OpenAI and Anthropic, offering features such as single sign‑on, usage budgeting, and request logging. Designed for on‑premises deployment, it enables organizations to run large language model interfaces behind their own infrastructure while maintaining control over data and access.
image: https://kaeso.app/social/home.jpg
json_schemas:
- name: CredentialCreate
  property_count: 9
  slug: kaeso-app-credential-create
- name: CredentialView
  property_count: 19
  slug: kaeso-app-credential-view
- name: List_CredentialView
  property_count: 3
  slug: kaeso-app-list-credential-view
- name: List_LogView
  property_count: 3
  slug: kaeso-app-list-log-view
- name: List_PlaygroundModel
  property_count: 3
  slug: kaeso-app-list-playground-model
- name: List_ProviderView
  property_count: 3
  slug: kaeso-app-list-provider-view
jsonld:
- class_count: 120
  name: Kaeso App Context
  property_count: 222
  slug: kaeso-app-context
layout: provider
modified: '2026-11-16'
name: Kaeso
nav: Providers
network: true
overview: 'Kaeso publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agents API, Auth API, Instance API, and 7 more. Tagged areas include Artificial Intelligence, Open Source, Rust, Self-Hosted, and Gateways.


  The Kaeso catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kaeso''s developer surface includes changelog, authentication, documentation, and 19 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Kaeso API Rules
  rule_count: 60
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 13
  slug: kaeso-app-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 69.4
    developer_ergonomics: 27.2
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kaeso-app/kaeso-app-2026-12-08T222313.png
security:
- kind: authentication
  name: Kaeso Authentication
  slug: kaeso-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Kaeso Domain Security
  slug: kaeso-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kaeso Vulnerability Disclosure
  slug: kaeso-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kaeso-app
tags:
- Artificial Intelligence
- Open Source
- Rust
- Self-Hosted
- Gateways
- LLM
website: https://kaeso.app
---
