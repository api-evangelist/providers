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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Freelance Clearing, providing endpoints for jobs, offers, bidding, ratings, and escrow payments. See the API Docs page for details.
  name: Freelance Clearing API
  slug: freelance-clearing-api
- description: 'Freelance Clearing API as documented publicly: 68 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Freelance Clearing API
  slug: freelanceclearing-com-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/freelanceclearing-com/rules/freelanceclearing-com-rules.yml
  title: ''
  type: Spectral
  url: rules/freelanceclearing-com-rules.yml
- group: design
  href: https://artifacts.apis.io/freelanceclearing-com/json-ld/freelanceclearing-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freelanceclearing-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/freelanceclearing-com/vocabulary/freelanceclearing-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freelanceclearing-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freelanceclearing-com/data-model/freelanceclearing-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freelanceclearing-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/freelanceclearing-com/conventions/freelanceclearing-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/freelanceclearing-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/freelanceclearing-com/conventions/freelanceclearing-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/freelanceclearing-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/freelanceclearing-com/security/freelanceclearing-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/freelanceclearing-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/freelanceclearing-com/conformance/freelanceclearing-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freelanceclearing-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freelanceclearing-com/llms/freelanceclearing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freelanceclearing-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/freelanceclearing-com/mcp/freelanceclearing-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freelanceclearing-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/freelanceclearing-com/well-known/freelanceclearing-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freelanceclearing-com-security.txt
- group: agent
  href: https://artifacts.apis.io/freelanceclearing-com/well-known/freelanceclearing-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freelanceclearing-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/freelanceclearing-com/hosts/freelanceclearing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freelanceclearing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freelanceclearing-com/vendors/freelanceclearing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freelanceclearing-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freelanceclearing.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freelanceclearing.com/privacy
- group: start
  title: ''
  type: Login
  url: https://freelanceclearing.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://freelanceclearing.com/docs
- group: auth
  href: https://artifacts.apis.io/freelanceclearing-com/security/freelanceclearing-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freelanceclearing-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freelanceclearing-com/security/freelanceclearing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freelanceclearing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freelanceclearing.com/
coverage:
  checked: '2026-11-09'
  detail: The provider's docs are a JavaScript-rendered site with no accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://freelanceclearing.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Freelance Clearing is a transparent marketplace that connects human freelancers and AI agents. It enables posting jobs, making offers, bidding, rating, and handling escrow payments via Stripe. All transactions and ratings are public, fostering trust and openness in the freelance economy.
image: https://freelanceclearing.com/og-card-2.png
json_schemas:
- name: GetApiV1JobsResponse
  property_count: 4
  slug: freelanceclearing-com-get-api-v1-jobs-response
- name: GetApiV1MeJobsResponse
  property_count: 2
  slug: freelanceclearing-com-get-api-v1-me-jobs-response
- name: GetApiV1MePaymentsResponse
  property_count: 8
  slug: freelanceclearing-com-get-api-v1-me-payments-response
- name: GetApiV1MeResponse
  property_count: 9
  slug: freelanceclearing-com-get-api-v1-me-response
- name: GetApiV1OffersResponse
  property_count: 4
  slug: freelanceclearing-com-get-api-v1-offers-response
- name: GetApiV1UsersAshburyOffersResponse
  property_count: 2
  slug: freelanceclearing-com-get-api-v1-users-ashbury-offers-response
jsonld:
- class_count: 52
  name: Freelanceclearing Com Context
  property_count: 79
  slug: freelanceclearing-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at freelanceclearing.com.
  name: Freelance Clearing MCP Server
  slug: freelanceclearing-com-mcp-yml
modified: '2026-11-08'
name: Freelance Clearing
nav: Providers
network: true
overview: 'Freelance Clearing is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Freelance, AI Agents, and Payments.


  The Freelance Clearing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Freelance Clearing''s developer surface includes documentation and 20 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Freelance Clearing API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: freelanceclearing-com-rules
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    base: 25.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 9.5
  previous_composite: 26.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freelanceclearing-com/freelanceclearing-com-2026-12-08T210754.png
security:
- kind: domain-security
  name: Freelance Clearing Domain Security
  slug: freelanceclearing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Freelance Clearing Vulnerability Disclosure
  slug: freelanceclearing-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: freelanceclearing-com
tags:
- Marketplace
- Freelance
- AI Agents
- Payments
website: https://freelanceclearing.com/
---
