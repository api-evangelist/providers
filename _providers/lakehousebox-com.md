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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LakehouseBox provides a data ingestion API for Ecowitt weather stations and other sources, documented in the technical reference.
  name: LakehouseBox API
  slug: lakehousebox-api
- baseURL: https://api.lakehousebox.com
  baseurl_source: declared
  description: 'LakehouseBox API as documented publicly: 75 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: LakehouseBox API
  slug: lakehousebox-com-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/lakehousebox-com/rules/lakehousebox-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lakehousebox-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lakehousebox-com/json-ld/lakehousebox-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lakehousebox-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lakehousebox-com/vocabulary/lakehousebox-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lakehousebox-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lakehousebox-com/data-model/lakehousebox-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lakehousebox-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/lakehousebox-com/cli/lakehousebox-com-cli.yml
  title: ''
  type: CLI
  url: cli/lakehousebox-com-cli.yml
- group: design
  href: https://artifacts.apis.io/lakehousebox-com/conventions/lakehousebox-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lakehousebox-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lakehousebox-com/conventions/lakehousebox-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lakehousebox-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://lakehousebox.com/legal/security/
- group: auth
  href: https://artifacts.apis.io/lakehousebox-com/authentication/lakehousebox-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lakehousebox-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lakehousebox-com/conformance/lakehousebox-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lakehousebox-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lakehousebox-com/llms/lakehousebox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lakehousebox-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lakehousebox-com/well-known/lakehousebox-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lakehousebox-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lakehousebox-com/well-known/lakehousebox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lakehousebox-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lakehousebox-com/hosts/lakehousebox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lakehousebox-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lakehousebox.com
- group: start
  title: ''
  type: SignUp
  url: https://lakehousebox.com/signup
- group: auth
  title: ''
  type: Security
  url: https://lakehousebox.com/legal/security/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lakehousebox
- group: operate
  title: ''
  type: ChangeLog
  url: https://lakehousebox.com/docs/changelog/
- group: company
  title: ''
  type: Blog
  url: https://lakehousebox.com/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.lakehousebox.com</code
- group: auth
  href: https://artifacts.apis.io/lakehousebox-com/security/lakehousebox-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lakehousebox-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lakehousebox-com/security/lakehousebox-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lakehousebox-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lakehousebox-com/security/lakehousebox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lakehousebox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lakehousebox.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lakehousebox.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://lakehousebox.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://lakehousebox.com/docs/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://lakehousebox.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lakehousebox.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lakehousebox.com/legal/privacy/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lakehousebox/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lakehousebox.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-14'
  detail: Documentation is provided as HTML pages without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://lakehousebox.com/docs/guides/ecowitt/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: LakehouseBox provides data infrastructure tailored for AI agents, offering managed Apache Iceberg tables, hosted agents, and compute resources to query them. Operated in Europe with a free‑to‑start tier, it enables seamless data ingestion, transformation, and querying via familiar tools like DuckDB, Spark, and Trino. The platform emphasizes secure, scalable storage and easy integration for AI‑driven applications, backed by robust APIs and comprehensive documentation.
image: https://lakehousebox.com/og/home-0336765c59.jpg
json_schemas:
- name: GetV1OauthAuthorizePendingResponse
  property_count: 17
  slug: lakehousebox-com-get-v1-oauth-authorize-pending-response
- name: GetWellKnownOauthAuthorizationServerResponse
  property_count: 17
  slug: lakehousebox-com-get-well-known-oauth-authorization-server-response
- name: PostOauthRegisterResponse
  property_count: 14
  slug: lakehousebox-com-post-oauth-register-response
- name: PostV1AgentIdentityResponse
  property_count: 16
  slug: lakehousebox-com-post-v1-agent-identity-response
- name: PostV1SignupResponse
  property_count: 15
  slug: lakehousebox-com-post-v1-signup-response
- name: PostV1WarehousesResponse
  property_count: 17
  slug: lakehousebox-com-post-v1-warehouses-response
jsonld:
- class_count: 110
  name: Lakehousebox Com Context
  property_count: 234
  slug: lakehousebox-com-context
layout: provider
modified: '2026-11-14'
name: LakehouseBox
nav: Providers
network: true
overview: 'LakehouseBox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data Infrastructure, AI Agents, Cloud Services, Open Data, and Lakehouse.


  The LakehouseBox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LakehouseBox''s developer surface includes CLI, authentication, signup flow, changelog, engineering blog, documentation, API reference, and 26 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: LakehouseBox API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 5
  slug: lakehousebox-com-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.16
      facet: regulatory
      mean: 13.3
      score: 34.4
      weight: 0.15
    base: 45.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 48.6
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lakehousebox-com/lakehousebox-com-2026-12-08T223847.png
security:
- kind: authentication
  name: LakehouseBox Authentication
  slug: lakehousebox-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LakehouseBox Domain Security
  slug: lakehousebox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LakehouseBox Vulnerability Disclosure
  slug: lakehousebox-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LakehouseBox Trust Center
  slug: lakehousebox-com-trust-center
  summary_line: GDPR
slug: lakehousebox-com
tags:
- Data Infrastructure
- AI Agents
- Cloud Services
- Open Data
- Lakehouse
website: https://lakehousebox.com/
---
