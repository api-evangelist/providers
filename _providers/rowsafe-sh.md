---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 34.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Rowsafe API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Rowsafe API
  slug: rowsafe-sh-api
artifact_total: 12
asyncapis:
- description: ''
  name: Rowsafe Sh Webhooks
  slug: rowsafe-sh-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/rowsafe-sh/plans/rowsafe-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rowsafe-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rowsafe-sh/rules/rowsafe-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/rowsafe-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/rowsafe-sh/json-ld/rowsafe-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rowsafe-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/rowsafe-sh/vocabulary/rowsafe-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rowsafe-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rowsafe-sh/asyncapi/rowsafe-sh-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rowsafe-sh-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rowsafe-sh/data-model/rowsafe-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rowsafe-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/rowsafe-sh/cli/rowsafe-sh-cli.yml
  title: ''
  type: CLI
  url: cli/rowsafe-sh-cli.yml
- group: design
  href: https://artifacts.apis.io/rowsafe-sh/conformance/rowsafe-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rowsafe-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rowsafe-sh/llms/rowsafe-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rowsafe-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/rowsafe-sh/well-known/rowsafe-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rowsafe-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/rowsafe-sh/hosts/rowsafe-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rowsafe-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/rowsafe-sh/vendors/rowsafe-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rowsafe-sh-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://rowsafe.sh/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://rowsafe.sh/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://rowsafe.sh/docs/reference/cli
- group: start
  title: ''
  type: SignUp
  url: https://app.rowsafe.sh/sign-up
- group: start
  title: ''
  type: GettingStarted
  url: https://rowsafe.sh/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/rowsafe-sh/security/rowsafe-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rowsafe-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rowsafe.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://rowsafe.sh/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://rowsafe.sh/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rowsafe.sh/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rowsafe.sh/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://rowsafe.sh/status
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found despite probing known spec endpoints.
  evidence:
  - status: 404
    url: https://api.rowsafe.sh/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Rowsafe provides managed database services, offering both cloud-hosted and BYOC (bring your own cloud) options. It supports PostgreSQL, MySQL, MariaDB, ClickHouse, Valkey, OpenSearch, Qdrant, and Meilisearch, with features like AI agents, automated performance tuning, backup, and security monitoring. The platform includes a dashboard for query analysis and optimization, free tier for a single server, and pricing starting at $10 per month.
image: https://rowsafe.sh/opengraph-image
json_schemas:
- name: GetV1DatabasesRefLogsOverviewResponse
  property_count: 4
  slug: rowsafe-sh-get-v1-databases-ref-logs-overview-response
- name: PostV1AskRequest
  property_count: 5
  slug: rowsafe-sh-post-v1-ask-request
- name: PostV1AskResponse
  property_count: 2
  slug: rowsafe-sh-post-v1-ask-response
- name: PostV1LogDestinationsRequest
  property_count: 5
  slug: rowsafe-sh-post-v1-log-destinations-request
- name: PutV1AskKeyRequest
  property_count: 4
  slug: rowsafe-sh-put-v1-ask-key-request
- name: PutV1AskSettingsRequest
  property_count: 1
  slug: rowsafe-sh-put-v1-ask-settings-request
jsonld:
- class_count: 11
  name: Rowsafe Sh Context
  property_count: 26
  slug: rowsafe-sh-context
layout: provider
modified: '2026-11-24'
name: Rowsafe
nav: Providers
network: true
overview: 'Rowsafe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, Cloud, Managed Service, and Open Source.


  The Rowsafe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rowsafe''s developer surface includes CLI, changelog, API reference, signup flow, getting-started guide, documentation, pricing, and 17 more developer resources.'
plans:
- name: Rowsafe Plans Pricing
  plan_count: 3
  slug: rowsafe-sh-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Rowsafe API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: rowsafe-sh-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 40.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 45.2
  previous_composite: 42.4
  provenance:
    conformance: derived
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rowsafe Domain Security
  slug: rowsafe-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rowsafe-sh
tags:
- Company
- Database
- Cloud
- Managed Service
- Open Source
website: https://rowsafe.sh/
---
