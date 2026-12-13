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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: carstat-app Agentic Access
  operation_count: 16
  slug: carstat-app-agentic-access
  summary_line: 16 operations
api_count: 2
apis:
- baseURL: https://api.carstat.app
  baseurl_source: declared
  description: Browse and retrieve NHTSA recall campaigns. Use the discovery endpoints (years → makes → models) to navigate available data, then fetch all recall campaigns for a specific vehicle.
  name: carstat-app Recalls API
  slug: carstat-app-recalls-api
- baseURL: https://api.carstat.app
  baseurl_source: declared
  description: Browse and retrieve NHTSA 5-star crash test ratings. Use the discovery endpoints (years → makes → models) to navigate available data, then fetch frontal, side, pole, and rollover ratings for a specifi
  name: carstat-app Safety Ratings API
  slug: carstat-app-safety-ratings-api
- baseURL: https://api.carstat.app
  baseurl_source: declared
  description: Retrieve full 250+ field engineering specifications. Browse years → makes → models → modifications to get a modification_id, then fetch the full spec sheet. Also supports metric-based search.
  name: carstat-app Vehicle Specifications API
  slug: carstat-app-vehicle-specifications-api
- baseURL: https://api.carstat.app
  baseurl_source: declared
  description: Decode a VIN into its manufacturer, model, model year, origin and build plant. It answers for vehicle classes the specification catalog does not cover.
  name: carstat-app VIN Decoding API
  slug: carstat-app-vin-decoding-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/carstat-app/capabilities/carstat-app-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/carstat-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/carstat-app/agentic-access/carstat-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carstat-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/carstat-app/plans/carstat-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carstat-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/carstat-app/rules/carstat-app-rules.yml
  title: ''
  type: Spectral
  url: rules/carstat-app-rules.yml
- group: design
  href: https://artifacts.apis.io/carstat-app/json-ld/carstat-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carstat-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/carstat-app/vocabulary/carstat-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carstat-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/carstat-app/data-model/carstat-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carstat-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/carstat-app/cli/carstat-app-cli.yml
  title: ''
  type: CLI
  url: cli/carstat-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/carstat-app/changelog/carstat-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/carstat-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/carstat-app/errors/carstat-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carstat-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carstat-app/conformance/carstat-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carstat-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/carstat-app/llms/carstat-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carstat-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/carstat-app/well-known/carstat-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carstat-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/carstat-app/hosts/carstat-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carstat-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/carstat-app/vendors/carstat-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carstat-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carstat.app/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://carstat.app/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carstat.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://carstat.app/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.openai.com/api/docs/guides/custom-mcp-server
- group: docs
  title: ''
  type: APIReference
  url: https://carstat.app/api-docs
- group: auth
  href: https://artifacts.apis.io/carstat-app/authentication/carstat-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carstat-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/carstat-app/security/carstat-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carstat-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carstat.app/
- group: commercial
  href: https://artifacts.apis.io/carstat-app/terms/carstat-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carstat-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carstat-app/privacy/carstat-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carstat-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carstat-app/eligibility/carstat-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carstat-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carstat-app/ai-preferences/carstat-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carstat-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carstat-app/data-license/carstat-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carstat-app-data-license.yml
created: '2026-10-30'
description: Carstat provides a comprehensive vehicle data API offering specifications, VIN decoding, NHTSA recall information, and safety ratings. The RESTful service and native MCP server enable developers and AI agents to retrieve detailed car make, model, configuration, and safety data across global markets, supporting prepaid credit plans without monthly subscriptions.
finops:
- has_sources: true
  method: derived
  name: carstat-app Finops
  primary_unit: ''
  service_category: ''
  slug: carstat-app-finops
  template: true
image: https://carstat.app/social-preview.png
json_schemas:
- name: recall
  property_count: 7
  slug: carstat-app-recall
- name: safety_rating
  property_count: 20
  slug: carstat-app-safety-rating
- name: search_results_response
  property_count: 5
  slug: carstat-app-search-results-response
- name: vehicle_specs_response
  property_count: 10
  slug: carstat-app-vehicle-specs-response
- name: vin_decode_response
  property_count: 15
  slug: carstat-app-vin-decode-response
- name: vin_specs_response
  property_count: 9
  slug: carstat-app-vin-specs-response
jsonld:
- class_count: 10
  name: Carstat App Context
  property_count: 67
  slug: carstat-app-context
layout: provider
modified: '2026-10-30'
name: carstat-app
nav: Providers
network: true
overview: 'carstat-app publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Recalls API, Safety Ratings API, Vehicle Specifications API, and 1 more. Tagged areas include Company, Automotive, Data, and Vehicles.


  The carstat-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  carstat-app''s developer surface includes CLI, changelog, pricing, getting-started guide, API reference, authentication, and 23 more developer resources.'
plans:
- name: carstat-app Plans Pricing
  plan_count: 2
  slug: carstat-app-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: carstat-app API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: carstat-app-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 51.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.08
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/carstat-app/carstat-app-2026-11-03T123418.png
security:
- kind: authentication
  name: carstat-app Authentication
  slug: carstat-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: carstat-app Domain Security
  slug: carstat-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carstat-app
tags:
- Company
- Automotive
- Data
- Vehicles
website: https://carstat.app/
---
