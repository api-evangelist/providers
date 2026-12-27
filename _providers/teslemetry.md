---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 144
  human_in_the_loop: 16
  name: Teslemetry Agentic Access
  operation_count: 205
  slug: teslemetry-agentic-access
  summary_line: 205 operations · 144 acting · 16 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Rules that run API calls when vehicle telemetry changes, or on a schedule
  name: Teslemetry Automations API
  slug: teslemetry-automations-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: The Charging API from Teslemetry — 3 operation(s) for charging.
  name: Teslemetry Charging API
  slug: teslemetry-charging-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Energy product endpoints
  name: Teslemetry Energy API
  slug: teslemetry-energy-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Energy command endpoints
  name: Teslemetry Energy Command API
  slug: teslemetry-energy-command-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Products endpoint
  name: Teslemetry General API
  slug: teslemetry-general-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Teslemetry specific endpoints
  name: Teslemetry Meta API
  slug: teslemetry-meta-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Teslemetry streaming endpoint
  name: Teslemetry Streaming API
  slug: teslemetry-streaming-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Tesla user account informations
  name: Teslemetry User API
  slug: teslemetry-user-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Vehicle data endpoints
  name: Teslemetry Vehicle API
  slug: teslemetry-vehicle-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Vehicle command endpoints
  name: Teslemetry Vehicle Command API
  slug: teslemetry-vehicle-command-api
- baseURL: https://api.teslemetry.com
  baseurl_source: declared
  description: Vehicle commands specific to Teslemetry
  name: Teslemetry Vehicle Custom Commands API
  slug: teslemetry-vehicle-custom-commands-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/teslemetry/capabilities/teslemetry-capability-edges.yml
  title: Teslemetry Business Capability Map
  type: CapabilityMap
  url: capabilities/teslemetry-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/teslemetry/agentic-access/teslemetry-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teslemetry-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/teslemetry/plans/teslemetry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teslemetry-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/teslemetry/rules/teslemetry-rules.yml
  title: ''
  type: Spectral
  url: rules/teslemetry-rules.yml
- group: design
  href: https://artifacts.apis.io/teslemetry/json-ld/teslemetry-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teslemetry-context.jsonld
- group: design
  href: https://artifacts.apis.io/teslemetry/vocabulary/teslemetry-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teslemetry-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/teslemetry/data-model/teslemetry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teslemetry-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://teslemetry.com/docs/about/security
- group: auth
  href: https://artifacts.apis.io/teslemetry/authentication/teslemetry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teslemetry-authentication.yml
- group: design
  href: https://artifacts.apis.io/teslemetry/errors/teslemetry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teslemetry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teslemetry/conformance/teslemetry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teslemetry-conformance.yml
- group: agent
  href: https://artifacts.apis.io/teslemetry/llms/teslemetry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teslemetry-llms.txt
- group: auth
  href: https://artifacts.apis.io/teslemetry/well-known/teslemetry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teslemetry-security.txt
- group: agent
  href: https://artifacts.apis.io/teslemetry/well-known/teslemetry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teslemetry-well-known.yml
- group: other
  href: https://artifacts.apis.io/teslemetry/hosts/teslemetry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teslemetry-hosts.yml
- group: other
  href: https://artifacts.apis.io/teslemetry/vendors/teslemetry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teslemetry-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://teslemetry.com/console
- group: commercial
  title: ''
  type: Pricing
  url: https://teslemetry.com/pricing
- group: start
  title: ''
  type: Login
  url: https://teslemetry.com/login
- group: auth
  href: https://artifacts.apis.io/teslemetry/security/teslemetry-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teslemetry-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teslemetry/security/teslemetry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teslemetry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teslemetry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://teslemetry.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://teslemetry.com/docs/about/about
- group: start
  title: ''
  type: GettingStarted
  url: https://teslemetry.com/docs/getting-started/initial-setup
- group: operate
  title: ''
  type: Support
  url: https://teslemetry.com/docs/about/privacy
- group: company
  title: ''
  type: Blog
  url: https://teslemetry.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teslemetry.com/docs/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teslemetry.com/docs/about/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teslemetry.com
created: '2026-11-16'
description: Teslemetry provides a proxy to the Tesla Fleet API, enabling DIY automation and integration with Home Assistant, Powerwall, Solar, and other Tesla energy products. It offers real‑time telemetry, webhooks, and server‑sent events for vehicle and energy data, supporting platforms such as Home Assistant, Homey, Homebridge, Node‑RED, and n8n.
image: https://teslemetry.com/_og/d/c_Saas,s_2ihGp8XCjZ-gTlZ6.png
json_schemas:
- name: vehicleConfigWritableFields
  property_count: 255
  slug: teslemetry-def-10
- name: automationCondition
  property_count: 0
  slug: teslemetry-def-12
- name: automationConditionResult
  property_count: 0
  slug: teslemetry-def-15
- name: Live Status
  property_count: 14
  slug: teslemetry-def-6
- name: Site Info
  property_count: 27
  slug: teslemetry-def-7
- name: vehicleConfigFields
  property_count: 255
  slug: teslemetry-def-9
jsonld:
- class_count: 7
  name: Teslemetry Context
  property_count: 302
  slug: teslemetry-context
layout: provider
modified: '2026-11-16'
name: Teslemetry
nav: Providers
network: true
overview: 'Teslemetry publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Automations API, Charging API, Energy API, and 8 more. Tagged areas include Company, Tesla, Fleet API, Home Automation, and Energy.


  The Teslemetry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Teslemetry''s developer surface includes authentication, sandbox, pricing, documentation, API reference, getting-started guide, support, and 23 more developer resources.'
plans:
- name: Teslemetry Plans Pricing
  plan_count: 5
  slug: teslemetry-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Teslemetry API Rules
  rule_count: 54
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 10
  slug: teslemetry-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 13.2
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.03
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 53.5
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Teslemetry Authentication
  slug: teslemetry-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Teslemetry Domain Security
  slug: teslemetry-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Teslemetry Vulnerability Disclosure
  slug: teslemetry-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: teslemetry
tags:
- Company
- Tesla
- Fleet API
- Home Automation
- Energy
website: https://teslemetry.com/
---
