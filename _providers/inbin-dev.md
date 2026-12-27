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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 34.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Inbin email trust layer, enabling disposable inboxes and AI email verification.
  name: Inbin API
  slug: inbin-api
- baseURL: https://api.inbin.dev/v1
  baseurl_source: declared
  description: 'Inbin API as documented publicly: 59 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Inbin API
  slug: inbin-dev-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/inbin-dev/capabilities/inbin-dev-capability-edges.yml
  title: Inbin Business Capability Map
  type: CapabilityMap
  url: capabilities/inbin-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/inbin-dev/plans/inbin-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inbin-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inbin-dev/rules/inbin-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/inbin-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/inbin-dev/json-ld/inbin-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inbin-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/inbin-dev/vocabulary/inbin-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inbin-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inbin-dev/data-model/inbin-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inbin-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/inbin-dev/conformance/inbin-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inbin-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inbin-dev/llms/inbin-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inbin-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/inbin-dev/mcp/inbin-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inbin-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/inbin-dev/well-known/inbin-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inbin-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/inbin-dev/hosts/inbin-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inbin-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/inbin-dev/vendors/inbin-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inbin-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/inbin-dev/packages/inbin-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/inbin-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/inbin-dev/packages/inbin-dev-packages.yml
  title: ''
  type: Packages
  url: packages/inbin-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inbin.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inbin.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://inbin.dev/login
- group: auth
  href: https://artifacts.apis.io/inbin-dev/security/inbin-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inbin-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inbin.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://inbin.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://inbin.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://inbin.dev/pricing
- group: company
  title: ''
  type: About
  url: https://inbin.dev/about
- group: start
  title: ''
  type: GettingStarted
  url: https://inbin.dev/quickstart.md
coverage:
  checked: '2026-11-12'
  detail: Provider documentation lists API reference but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are available.
  evidence:
  - status: 200
    url: https://inbin.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Inbin provides a trust layer between email and AI agents, checking every inbound email before an AI reads it and every outbound email before it is sent. It offers a disposable inbox for verification codes without requiring an account, and allows agents to claim the address later. The service aims to prevent prompt injection, hallucinations, and malicious content from influencing AI behavior, ensuring secure and reliable email handling for AI applications.
image: https://inbin.dev/opengraph-image?899a86f001780fe8
json_schemas:
- name: GetConfirmationsAwaitResponse
  property_count: 4
  slug: inbin-dev-get-confirmations-await-response
- name: PostBackfillRequest
  property_count: 3
  slug: inbin-dev-post-backfill-request
- name: PostEventsIdSharesResponse
  property_count: 3
  slug: inbin-dev-post-events-id-shares-response
- name: PostInboxesResponse
  property_count: 4
  slug: inbin-dev-post-inboxes-response
- name: PostSendsRequest
  property_count: 5
  slug: inbin-dev-post-sends-request
- name: PostSendsResponse
  property_count: 6
  slug: inbin-dev-post-sends-response
jsonld:
- class_count: 23
  name: Inbin Dev Context
  property_count: 43
  slug: inbin-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at inbin.dev requiring an API key.
  name: Inbin MCP Server
  slug: inbin-dev-mcp-yml
modified: '2026-11-12'
name: Inbin
nav: Providers
network: true
overview: 'Inbin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Email API, AI Integration, Security, and Software-as-a-Service.


  The Inbin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inbin''s developer surface includes documentation, API reference, pricing, getting-started guide, and 20 more developer resources.'
plans:
- name: Inbin Plans Pricing
  plan_count: 4
  slug: inbin-dev-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Inbin API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: inbin-dev-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 37.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 38.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inbin-dev/inbin-dev-2026-12-08T220248.png
security:
- kind: domain-security
  name: Inbin Domain Security
  slug: inbin-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inbin-dev
tags:
- Developer Tools
- Email API
- AI Integration
- Security
- Software-as-a-Service
website: https://inbin.dev/
---
