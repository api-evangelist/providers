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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: gmaps.dev Agentic Access
  operation_count: 19
  slug: gmaps-dev-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.gmaps.dev/v1
  baseurl_source: declared
  description: The Attributions API from gmaps.dev — 1 operation(s) for attributions.
  name: gmaps.dev Attributions API
  slug: gmaps-dev-attributions-api
- baseURL: https://api.gmaps.dev/v1
  baseurl_source: declared
  description: The Collections API from gmaps.dev — 4 operation(s) for collections.
  name: gmaps.dev Collections API
  slug: gmaps-dev-collections-api
- baseURL: https://api.gmaps.dev/v1
  baseurl_source: declared
  description: The Coverage API from gmaps.dev — 1 operation(s) for coverage.
  name: gmaps.dev Coverage API
  slug: gmaps-dev-coverage-api
- baseURL: https://api.gmaps.dev/v1
  baseurl_source: declared
  description: The Exports API from gmaps.dev — 2 operation(s) for exports.
  name: gmaps.dev Exports API
  slug: gmaps-dev-exports-api
- baseURL: https://api.gmaps.dev/v1
  baseurl_source: declared
  description: The Places API from gmaps.dev — 2 operation(s) for places.
  name: gmaps.dev Places API
  slug: gmaps-dev-places-api
- baseURL: https://api.gmaps.dev/v1
  baseurl_source: declared
  description: The Usage API from gmaps.dev — 1 operation(s) for usage.
  name: gmaps.dev Usage API
  slug: gmaps-dev-usage-api
- baseURL: https://api.gmaps.dev/v1
  baseurl_source: declared
  description: The Webhooks API from gmaps.dev — 4 operation(s) for webhooks.
  name: gmaps.dev Webhooks API
  slug: gmaps-dev-webhooks-api
artifact_total: 17
asyncapis:
- description: ''
  name: Gmaps Dev Webhooks
  slug: gmaps-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/gmaps-dev/capabilities/gmaps-dev-capability-edges.yml
  title: gmaps.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/gmaps-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gmaps-dev/agentic-access/gmaps-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gmaps-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gmaps-dev/plans/gmaps-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gmaps-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gmaps-dev/rules/gmaps-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/gmaps-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/gmaps-dev/json-ld/gmaps-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gmaps-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/gmaps-dev/vocabulary/gmaps-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gmaps-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gmaps-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gmaps-dev/asyncapi/gmaps-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gmaps-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gmaps-dev/data-model/gmaps-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gmaps-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/gmaps-dev/conventions/gmaps-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gmaps-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/gmaps-dev/conventions/gmaps-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gmaps-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gmaps-dev/security/gmaps-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gmaps-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gmaps-dev/errors/gmaps-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gmaps-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gmaps-dev/conformance/gmaps-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gmaps-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gmaps-dev/llms/gmaps-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gmaps-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/gmaps-dev/well-known/gmaps-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gmaps-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/gmaps-dev/well-known/gmaps-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gmaps-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/gmaps-dev/hosts/gmaps-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gmaps-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/gmaps-dev/vendors/gmaps-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gmaps-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/gmaps-dev/packages/gmaps-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/gmaps-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/gmaps-dev/packages/gmaps-dev-packages.yml
  title: ''
  type: Packages
  url: packages/gmaps-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gmaps.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gmaps.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://gmaps.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/gmaps-dev/authentication/gmaps-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gmaps-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gmaps-dev/security/gmaps-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gmaps-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gmaps-dev/security/gmaps-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gmaps-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gmaps.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://gmaps.dev/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://gmaps.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://gmaps.dev/docs/?lang=pt-BR#quickstart
created: '2026-11-10'
description: gmaps.dev provides a service that aggregates business listings from Google Maps and offers them via its own API. Users can query locations by region, coordinates, or spreadsheet, receiving data such as name, category, phone, website, address, coordinates, rating, reviews count, opening hours, and a Google Maps link. Free tier includes saved places, while each new place costs one credit. The platform targets AI agents, developers, and businesses needing location data without direct Google Maps API usage.
image: https://gmaps.dev/og.png
jsonld:
- class_count: 1
  name: Gmaps Dev Context
  property_count: 1
  slug: gmaps-dev-context
layout: provider
modified: '2026-11-10'
name: gmaps.dev
nav: Providers
network: true
overview: 'gmaps.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Attributions API, Collections API, Coverage API, and 4 more. Tagged areas include Leads, Location Data, Business-API, Google-Maps-Data, and AI Agents.


  The gmaps.dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  gmaps.dev''s developer surface includes API reference, authentication, documentation, pricing, getting-started guide, and 26 more developer resources.'
plans:
- name: gmaps.dev Plans Pricing
  plan_count: 4
  slug: gmaps-dev-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: gmaps.dev API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: gmaps-dev-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.03
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 48.3
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gmaps-dev/gmaps-dev-2026-12-08T212605.png
security:
- kind: authentication
  name: gmaps.dev Authentication
  slug: gmaps-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: gmaps.dev Domain Security
  slug: gmaps-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: gmaps.dev Vulnerability Disclosure
  slug: gmaps-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: gmaps-dev-export-collection
  slug: gmaps-dev-export-collection
  url: https://artifacts.apis.io/gmaps-dev/skills/gmaps-dev-export-collection.md
- name: gmaps-dev-places-search-and-get
  slug: gmaps-dev-places-search-and-get
  url: https://artifacts.apis.io/gmaps-dev/skills/gmaps-dev-places-search-and-get.md
slug: gmaps-dev
tags:
- Leads
- Location Data
- Business-API
- Google-Maps-Data
- AI Agents
website: https://gmaps.dev/
---
