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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Bitfreighter Agentic Access
  operation_count: 10
  slug: bitfreighter-agentic-access
  summary_line: 10 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.bitfreighter.com
  baseurl_source: declared
  description: '### Typical Load lifecycle (Shipper) ```mermaid sequenceDiagram participant S as Shipper participant B as Bitfreighter participant C as Carrier S-)B: EDI 850 B-)C: PurchaseOrder (webhook) S-)B: EDI 20'
  name: Bitfreighter EDI Events API
  slug: bitfreighter-edi-events-api
- baseURL: https://api.bitfreighter.com
  baseurl_source: declared
  description: Endpoints for our customers to use internally for deeper integration with the LiveQuote platform.
  name: Bitfreighter Internal API
  slug: bitfreighter-internal-api
- baseURL: https://api.bitfreighter.com
  baseurl_source: declared
  description: The Pricing API from Bitfreighter — 1 operation(s) for pricing.
  name: Bitfreighter Pricing API
  slug: bitfreighter-pricing-api
- baseURL: https://api.bitfreighter.com
  baseurl_source: declared
  description: Endpoints for posting and responding to real time rating requests in the LiveQuote platform.
  name: Bitfreighter Real Time Rating API
  slug: bitfreighter-real-time-rating-api
- baseURL: https://api.bitfreighter.com
  baseurl_source: declared
  description: The Sending EDI Events API from Bitfreighter — 1 operation(s) for sending edi events.
  name: Bitfreighter Sending EDI Events API
  slug: bitfreighter-sending-edi-events-api
- baseURL: https://api.bitfreighter.com
  baseurl_source: declared
  description: Endpoints for submitting spot loads to the LiveQuote platform.
  name: Bitfreighter Spot API
  slug: bitfreighter-spot-api
- baseURL: https://api.bitfreighter.com
  baseurl_source: declared
  description: Webhooks within our integration partner's systems that LiveQuote can call to act on loads. Requests to webhooks include an `Authorization` header with an example value of `Bearer YOUR_TOKEN_HERE`.
  name: Bitfreighter Webhooks API
  slug: bitfreighter-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Bitfreighter Webhooks
  slug: bitfreighter-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bitfreighter/agentic-access/bitfreighter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitfreighter-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bitfreighter/rules/bitfreighter-rules.yml
  title: ''
  type: Spectral
  url: rules/bitfreighter-rules.yml
- group: design
  href: https://artifacts.apis.io/bitfreighter/json-ld/bitfreighter-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitfreighter-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitfreighter/vocabulary/bitfreighter-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitfreighter-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bitfreighter/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bitfreighter/asyncapi/bitfreighter-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bitfreighter-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bitfreighter/data-model/bitfreighter-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitfreighter-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitfreighter/errors/bitfreighter-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitfreighter-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitfreighter/conformance/bitfreighter-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitfreighter-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bitfreighter/well-known/bitfreighter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitfreighter-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitfreighter/hosts/bitfreighter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitfreighter-hosts.yml
- group: other
  href: https://artifacts.apis.io/bitfreighter/vendors/bitfreighter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitfreighter-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.bitfreighter.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitfreighter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.bitfreighter.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitfreighter
- group: auth
  href: https://artifacts.apis.io/bitfreighter/authentication/bitfreighter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitfreighter-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitfreighter/security/bitfreighter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitfreighter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitfreighter.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.bitfreighter.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bitfreighter.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bitfreighter.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitfreighter.com/privacy-policy
created: '2026-11-15'
description: Bitfreighter provides freight connectivity solutions, offering EDI and API integrations that automate quoting, rating, and load management. Their platform enables shippers to connect faster, quote smarter, and automate the entire lifecycle of freight loads through pre-built maps and a robust rules engine. Services include LiveQuote, ShipConnect, and a Solutions Team to support integration and growth.
image: http://static1.squarespace.com/static/5e97a82074203d7e5d822017/t/6750a0b2734903320815ebdf/1736891494402/Screenshot+2024-12-04+at+12.34.16%E2%80%AFPM.png?format=1500w
json_schemas:
- name: CustomPricingEngineRequest
  property_count: 14
  slug: bitfreighter-custom-pricing-engine-request
- name: Internal Rate Request Response Schema
  property_count: 4
  slug: bitfreighter-internal-rate-request-response-schema
- name: Internal Rate Request Schema
  property_count: 14
  slug: bitfreighter-internal-rate-request-schema
- name: Rate Request Schema
  property_count: 15
  slug: bitfreighter-rate-request-schema
- name: Spot Load Batch Schema
  property_count: 0
  slug: bitfreighter-spot-load-batch-schema
- name: Spot Load Create or Update Schema
  property_count: 0
  slug: bitfreighter-spot-load-create-or-update-schema
jsonld:
- class_count: 72
  name: Bitfreighter Context
  property_count: 141
  slug: bitfreighter-context
layout: provider
modified: '2026-11-15'
name: Bitfreighter
nav: Providers
network: true
overview: 'Bitfreighter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including EDI Events API, Internal API, Pricing API, and 4 more. Tagged areas include Company, Freight, EDI, and Logistics.


  The Bitfreighter catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bitfreighter''s developer surface includes support, documentation, authentication, engineering blog, pricing, and 18 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Bitfreighter API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 7
  slug: bitfreighter-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.53
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 29.7
    discoverability: 57.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bitfreighter Authentication
  slug: bitfreighter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bitfreighter Domain Security
  slug: bitfreighter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: bitfreighter-real-time-rating
  slug: bitfreighter-real-time-rating
  url: https://artifacts.apis.io/bitfreighter/skills/bitfreighter-real-time-rating.md
- name: bitfreighter-webhooks-workflow
  slug: bitfreighter-webhooks-workflow
  url: https://artifacts.apis.io/bitfreighter/skills/bitfreighter-webhooks-workflow.md
slug: bitfreighter
tags:
- Company
- Freight
- EDI
- Logistics
website: https://bitfreighter.com/
---
