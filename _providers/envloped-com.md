---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    cli: quarter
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.envloped.com
  baseurl_source: declared
  description: 'Envloped API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Envloped API
  slug: envloped-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/envloped-com/capabilities/envloped-com-capability-edges.yml
  title: Envloped Business Capability Map
  type: CapabilityMap
  url: capabilities/envloped-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/envloped-com/plans/envloped-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/envloped-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/envloped-com/rules/envloped-com-rules.yml
  title: ''
  type: Spectral
  url: rules/envloped-com-rules.yml
- group: design
  href: https://artifacts.apis.io/envloped-com/json-ld/envloped-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/envloped-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/envloped-com/vocabulary/envloped-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/envloped-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/envloped-com/data-model/envloped-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/envloped-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/envloped-com/cli/envloped-com-cli.yml
  title: ''
  type: CLI
  url: cli/envloped-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/envloped-com/security/envloped-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envloped-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/envloped-com/authentication/envloped-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/envloped-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/envloped-com/conformance/envloped-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/envloped-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/envloped-com/llms/envloped-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/envloped-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/envloped-com/well-known/envloped-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/envloped-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/envloped-com/hosts/envloped-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/envloped-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/envloped-com/vendors/envloped-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/envloped-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://envloped.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://envloped.com/privacy
- group: company
  title: ''
  type: Website
  url: https://envloped.com/
- group: docs
  title: ''
  type: Documentation
  url: https://envloped.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://envloped.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://envloped.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://envloped.com/docs
coverage:
  checked: '2026-11-07'
  detail: Docs are available at https://envloped.com/docs but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract could be found.
  evidence:
  - status: 404
    url: https://api.envloped.com/openapi.json
  - status: 404
    url: https://api.envloped.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Envloped provides email infrastructure for the AI agent economy, offering native Model Context Protocol (MCP) support, agent‑first APIs, and intelligent workflows for autonomous systems. It enables transactional and marketing email capabilities with flexible pricing and developer tools.
image: https://envloped.com/og-image.png
json_schemas:
- name: GetV1ListsIdContactsResponse
  property_count: 4
  slug: envloped-com-get-v1-lists-id-contacts-response
- name: PatchV1ContactsIdRequest
  property_count: 5
  slug: envloped-com-patch-v1-contacts-id-request
- name: PostV1ContactsBatchRequest
  property_count: 2
  slug: envloped-com-post-v1-contacts-batch-request
- name: PostV1ContactsResponse
  property_count: 6
  slug: envloped-com-post-v1-contacts-response
- name: PostV1ListsResponse
  property_count: 1
  slug: envloped-com-post-v1-lists-response
- name: PostV1SegmentsRequest
  property_count: 2
  slug: envloped-com-post-v1-segments-request
jsonld:
- class_count: 35
  name: Envloped Com Context
  property_count: 51
  slug: envloped-com-context
layout: provider
modified: '2026-11-06'
name: Envloped
nav: Providers
network: true
overview: 'Envloped is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, AI Agents, MCP, Email API, and Developer Platform.


  The Envloped catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Envloped''s developer surface includes CLI, authentication, documentation, pricing, getting-started guide, and 16 more developer resources.'
plans:
- name: Envloped Plans Pricing
  plan_count: 2
  slug: envloped-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Envloped API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: envloped-com-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 36.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Envloped Authentication
  slug: envloped-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Envloped Domain Security
  slug: envloped-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: envloped-com
tags:
- Email
- AI Agents
- MCP
- Email API
- Developer Platform
website: https://envloped.com/
---
