---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: FoxAuth provides an OAuth 2.1 and OpenID Connect authorization server.
  name: FoxAuth
  slug: foxauth
- description: 'foxauth-dev API as documented publicly: 91 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: foxauth-dev API
  slug: foxauth-dev-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/foxauth-dev/capabilities/foxauth-dev-capability-edges.yml
  title: foxauth-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/foxauth-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/foxauth-dev/plans/foxauth-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foxauth-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foxauth-dev/rules/foxauth-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/foxauth-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/foxauth-dev/json-ld/foxauth-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foxauth-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/foxauth-dev/vocabulary/foxauth-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foxauth-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foxauth-dev/data-model/foxauth-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foxauth-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/foxauth-dev/authentication/foxauth-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foxauth-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/foxauth-dev/conformance/foxauth-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foxauth-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foxauth-dev/llms/foxauth-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foxauth-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/foxauth-dev/well-known/foxauth-dev-auth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foxauth-dev-auth-security.txt
- group: agent
  href: https://artifacts.apis.io/foxauth-dev/well-known/foxauth-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foxauth-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/foxauth-dev/hosts/foxauth-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foxauth-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/foxauth-dev/vendors/foxauth-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foxauth-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://foxauth.dev/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://foxauth.dev/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://foxauth.dev/docs/get-started/docker-compose/
- group: docs
  title: ''
  type: Documentation
  url: https://foxauth.dev/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://foxauth.dev/changelog/
- group: company
  title: ''
  type: Blog
  url: https://foxauth.dev/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://foxauth.dev/docs/reference/settings/
- group: auth
  href: https://artifacts.apis.io/foxauth-dev/security/foxauth-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foxauth-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foxauth-dev/security/foxauth-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxauth-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foxauth.dev/
coverage:
  checked: '2026-11-09'
  detail: Documentation is public but no OpenAPI, GraphQL, AsyncAPI, or gRPC spec could be found.
  evidence:
  - status: 200
    url: https://foxauth.dev/docs/reference/admin-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: 'foxauth-dev is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://foxauth.dev/og/index.png
json_schemas:
- name: GetAdminApiProjectsIdFederationProvideridResponse
  property_count: 8
  slug: foxauth-dev-get-admin-api-projects-id-federation-providerid-response
- name: GetAdminApiProjectsIdResponse
  property_count: 7
  slug: foxauth-dev-get-admin-api-projects-id-response
- name: GetAdminApiProjectsIdSummaryResponse
  property_count: 7
  slug: foxauth-dev-get-admin-api-projects-id-summary-response
- name: GetAdminApiProjectsIdUsersUidConnectedAccountsResponse
  property_count: 7
  slug: foxauth-dev-get-admin-api-projects-id-users-uid-connected-accounts-response
- name: GetAdminApiProjectsResponse
  property_count: 7
  slug: foxauth-dev-get-admin-api-projects-response
- name: PatchAdminApiProjectsIdRequest
  property_count: 7
  slug: foxauth-dev-patch-admin-api-projects-id-request
jsonld:
- class_count: 41
  name: Foxauth Dev Context
  property_count: 95
  slug: foxauth-dev-context
layout: provider
modified: '2026-11-08'
name: foxauth-dev
nav: Providers
network: true
overview: 'foxauth-dev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Authorization, OAuth, OpenID Connect, Identity and Access Management, and AI Agents.


  The foxauth-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  foxauth-dev''s developer surface includes authentication, pricing, getting-started guide, documentation, changelog, engineering blog, API reference, and 16 more developer resources.'
plans:
- name: foxauth-dev Plans Pricing
  plan_count: 2
  slug: foxauth-dev-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: foxauth-dev API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: foxauth-dev-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 34.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.94
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 35.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foxauth-dev/foxauth-dev-2026-12-08T210625.png
security:
- kind: authentication
  name: foxauth-dev Authentication
  slug: foxauth-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: foxauth-dev Domain Security
  slug: foxauth-dev-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: foxauth-dev Vulnerability Disclosure
  slug: foxauth-dev-vulnerability-disclosure
  summary_line: no policy recorded
slug: foxauth-dev
tags:
- Authorization
- OAuth
- OpenID Connect
- Identity and Access Management
- AI Agents
- MCP
website: https://foxauth.dev/
---
