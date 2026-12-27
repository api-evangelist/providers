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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sandbox.esw.com
  baseurl_source: declared
  description: ESW API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: ESW API
  slug: scalefast-api
artifact_total: 12
asyncapis:
- description: ''
  name: Scalefast Webhooks
  slug: scalefast-webhooks
common:
- group: other
  href: https://artifacts.apis.io/scalefast/capabilities/scalefast-capability-edges.yml
  title: ESW Business Capability Map
  type: CapabilityMap
  url: capabilities/scalefast-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/scalefast/rules/scalefast-rules.yml
  title: ''
  type: Spectral
  url: rules/scalefast-rules.yml
- group: design
  href: https://artifacts.apis.io/scalefast/json-ld/scalefast-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scalefast-context.jsonld
- group: design
  href: https://artifacts.apis.io/scalefast/vocabulary/scalefast-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scalefast-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scalefast/asyncapi/scalefast-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/scalefast-webhooks.yml
- group: design
  href: https://artifacts.apis.io/scalefast/data-model/scalefast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scalefast-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scalefast/changelog/scalefast-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scalefast-changelog.yml
- group: start
  href: https://artifacts.apis.io/scalefast/sandbox/scalefast-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/scalefast-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/scalefast/authentication/scalefast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scalefast-authentication.yml
- group: design
  href: https://artifacts.apis.io/scalefast/conformance/scalefast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scalefast-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scalefast/llms/scalefast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalefast-llms.txt
- group: agent
  href: https://artifacts.apis.io/scalefast/well-known/scalefast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scalefast-well-known.yml
- group: other
  href: https://artifacts.apis.io/scalefast/hosts/scalefast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scalefast-hosts.yml
- group: other
  href: https://artifacts.apis.io/scalefast/vendors/scalefast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scalefast-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esw.com/terms-and-conditions-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.esw.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esw.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://esw.com/resources/newsroom/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.esw.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://esw.com/resources/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.esw.com/getting-started/get-started-with-esw/readme
- group: docs
  title: ''
  type: Documentation
  url: https://developer.esw.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.esw.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/scalefast/security/scalefast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalefast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esw.com/
coverage:
  checked: '2026-11-30'
  detail: Provider documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after exhaustive probing.
  evidence:
  - status: 404
    url: https://api.esw.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: ESW (formerly Scalefast) is a global ecommerce platform that helps brands scale internationally by consolidating fragmented commerce infrastructure, handling payments, fulfillment, compliance, and customer experience across 200+ markets. With offices in the US, Ireland, Spain, the UK, France, Italy and Singapore, ESW serves leading retailers worldwide.
image: https://esw1.wpenginepowered.com/wp-content/uploads/2026/05/Linkedin-logo.png
json_schemas:
- name: GetReturnsV1IdentifierReturnOrdersResponse
  property_count: 6
  slug: scalefast-get-returns-v1-identifier-return-orders-response
- name: PostApiV2OrderResponse
  property_count: 7
  slug: scalefast-post-api-v2-order-response
- name: PostReturnsV1IdentifierLabelRequest
  property_count: 6
  slug: scalefast-post-returns-v1-identifier-label-request
- name: PostReturnsV1IdentifierLiteReturnOrdersResponse
  property_count: 7
  slug: scalefast-post-returns-v1-identifier-lite-return-orders-response
- name: PostReturnsV1IdentifierOrdersOrderreferenceReturnOrdersRespo
  property_count: 7
  slug: scalefast-post-returns-v1-identifier-orders-orderreference-return-orders-respo
- name: PostV1PickpackAdvancedshippingnoticeRequest
  property_count: 12
  slug: scalefast-post-v1-pickpack-advancedshippingnotice-request
jsonld:
- class_count: 26
  name: Scalefast Context
  property_count: 27
  slug: scalefast-context
layout: provider
modified: '2026-11-30'
name: ESW
nav: Providers
network: true
overview: 'ESW is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Platform, International, and B2B.


  The ESW catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ESW''s developer surface includes changelog, sandbox, authentication, support, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ESW API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: scalefast-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.39
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 53.5
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 35.4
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ESW Authentication
  slug: scalefast-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ESW Domain Security
  slug: scalefast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scalefast
tags:
- E-Commerce
- Platform
- International
- B2B
website: https://esw.com/
---
