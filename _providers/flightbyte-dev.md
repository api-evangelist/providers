---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 53.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: FlightByte Agentic Access
  operation_count: 18
  slug: flightbyte-dev-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.flightbyte.dev
  baseurl_source: declared
  description: Country names, emoji and SVG flags for airport data.
  name: FlightByte Countries API
  slug: flightbyte-dev-countries-api
- baseURL: https://api.flightbyte.dev
  baseurl_source: declared
  description: Look flights up, pick a leg, read the timeline.
  name: FlightByte Flights API
  slug: flightbyte-dev-flights-api
- baseURL: https://api.flightbyte.dev
  baseurl_source: declared
  description: Watch a flight and receive every change as a webhook.
  name: FlightByte Subscriptions API
  slug: flightbyte-dev-subscriptions-api
artifact_total: 18
asyncapis:
- description: ''
  name: Flightbyte Dev Webhooks
  slug: flightbyte-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/flightbyte-dev/agentic-access/flightbyte-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flightbyte-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flightbyte-dev/plans/flightbyte-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flightbyte-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/rules/flightbyte-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/flightbyte-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/json-ld/flightbyte-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flightbyte-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/vocabulary/flightbyte-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flightbyte-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flightbyte-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/asyncapi/flightbyte-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flightbyte-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/data-model/flightbyte-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flightbyte-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/conventions/flightbyte-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flightbyte-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/conventions/flightbyte-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flightbyte-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flightbyte-dev/authentication/flightbyte-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightbyte-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/errors/flightbyte-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flightbyte-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flightbyte-dev/conformance/flightbyte-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flightbyte-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flightbyte-dev/llms/flightbyte-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightbyte-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/flightbyte-dev/mcp/flightbyte-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flightbyte-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flightbyte-dev/well-known/flightbyte-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flightbyte-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/flightbyte-dev/hosts/flightbyte-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flightbyte-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/flightbyte-dev/vendors/flightbyte-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flightbyte-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/flightbyte-dev/packages/flightbyte-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/flightbyte-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/flightbyte-dev/packages/flightbyte-dev-packages.yml
  title: ''
  type: Packages
  url: packages/flightbyte-dev-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://flightbyte.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://app.flightbyte.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlightByte-dev
- group: start
  title: ''
  type: GettingStarted
  url: https://flightbyte.dev/docs/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.flightbyte.dev`
- group: docs
  title: ''
  type: APIReference
  url: https://flightbyte.dev/docs/reference
- group: auth
  href: https://artifacts.apis.io/flightbyte-dev/security/flightbyte-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightbyte-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flightbyte.dev
- group: docs
  title: ''
  type: Documentation
  url: https://flightbyte.dev/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flightbyte.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flightbyte.dev/privacy
created: '2026-12-23'
description: FlightByte provides a real‑time flight status API with signed webhooks, allowing developers to look up any flight by airline, number and date, and receive instant updates on gate changes, delays, cancellations, diversions and arrivals. The service offers a free tier, multiple SDKs (Node.js, Python, Go, Ruby, Dart) and a hosted MCP server for AI assistants, plus detailed documentation, pricing plans, and a test webhook receiver.
image: https://flightbyte.dev/opengraph-image
json_schemas:
- name: Country
  property_count: 7
  slug: flightbyte-dev-country
- name: CreateSubscriptionDto
  property_count: 12
  slug: flightbyte-dev-create-subscription-dto
- name: CreatedSubscription
  property_count: 23
  slug: flightbyte-dev-created-subscription
- name: FlightSnapshot
  property_count: 18
  slug: flightbyte-dev-flight-snapshot
- name: MaskedSubscription
  property_count: 21
  slug: flightbyte-dev-masked-subscription
- name: UpdateSubscriptionDto
  property_count: 5
  slug: flightbyte-dev-update-subscription-dto
jsonld:
- class_count: 30
  name: Flightbyte Dev Context
  property_count: 117
  slug: flightbyte-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flightbyte.dev.
  name: FlightByte MCP Server
  slug: flightbyte-dev-mcp-yml
modified: '2026-12-23'
name: FlightByte
nav: Providers
network: true
overview: 'FlightByte publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Countries API, Flights API, and Subscriptions API. Tagged areas include Company, Flights, Webhook, and Aviation.


  The FlightByte catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FlightByte''s developer surface includes authentication, pricing, getting-started guide, API reference, documentation, and 26 more developer resources.'
plans:
- name: FlightByte Plans Pricing
  plan_count: 8
  slug: flightbyte-dev-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: FlightByte API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 7
  slug: flightbyte-dev-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.02
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 57.6
    discoverability: 66.7
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FlightByte Authentication
  slug: flightbyte-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FlightByte Domain Security
  slug: flightbyte-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: flightbyte-dev-manage-subscription
  slug: flightbyte-dev-manage-subscription
  url: https://artifacts.apis.io/flightbyte-dev/skills/flightbyte-dev-manage-subscription.md
slug: flightbyte-dev
tags:
- Company
- Flights
- Webhook
- Aviation
website: https://flightbyte.dev
---
