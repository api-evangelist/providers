---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.mygeocode.com
  baseurl_source: declared
  description: 'My Geocode API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: My Geocode API
  slug: mygeocode-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/mygeocode/capabilities/mygeocode-capability-edges.yml
  title: My Geocode Business Capability Map
  type: CapabilityMap
  url: capabilities/mygeocode-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/mygeocode/rate-limits/mygeocode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mygeocode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mygeocode/plans/mygeocode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mygeocode-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mygeocode/rules/mygeocode-rules.yml
  title: ''
  type: Spectral
  url: rules/mygeocode-rules.yml
- group: design
  href: https://artifacts.apis.io/mygeocode/json-ld/mygeocode-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mygeocode-context.jsonld
- group: design
  href: https://artifacts.apis.io/mygeocode/vocabulary/mygeocode-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mygeocode-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mygeocode/data-model/mygeocode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mygeocode-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mygeocode/authentication/mygeocode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mygeocode-authentication.yml
- group: design
  href: https://artifacts.apis.io/mygeocode/conformance/mygeocode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mygeocode-conformance.yml
- group: other
  href: https://artifacts.apis.io/mygeocode/hosts/mygeocode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mygeocode-hosts.yml
- group: other
  href: https://artifacts.apis.io/mygeocode/vendors/mygeocode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mygeocode-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.mygeocode.com/signup
- group: build
  title: ''
  type: SDKs
  url: https://www.mygeocode.com/sdks/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mygeocode
- group: auth
  href: https://artifacts.apis.io/mygeocode/security/mygeocode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mygeocode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mygeocode.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mygeocode.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.mygeocode.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mygeocode.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mygeocode.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mygeocode.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.mygeocode.com/blog/
coverage:
  checked: '2026-11-15'
  detail: The public documentation at https://www.mygeocode.com/docs/ provides usage details but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://www.mygeocode.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: My Geocode provides simple, low‑cost geocoding, IP lookup, timezone and elevation APIs. Users can send GET requests to retrieve JSON data for forward and reverse geocoding, address autocomplete, postal code lookup, and IP‑based location services. The service offers a free tier of 2,500 requests per day without requiring an API key, and paid plans start at €0.0001 per request or a flat €50 monthly unlimited option. Documentation, SDKs, and a web dashboard are available, and the company emphasizes easy integration and transparent pricing.
image: https://www.mygeocode.com/assets/img/og-card.png
json_schemas:
- name: GetV1AutocompleteResponse
  property_count: 2
  slug: mygeocode-get-v1-autocomplete-response
- name: GetV1ElevationResponse
  property_count: 2
  slug: mygeocode-get-v1-elevation-response
- name: GetV1ForwardResponse
  property_count: 23
  slug: mygeocode-get-v1-forward-response
- name: GetV1PostcodeResponse
  property_count: 2
  slug: mygeocode-get-v1-postcode-response
- name: GetV1ReverseResponse
  property_count: 2
  slug: mygeocode-get-v1-reverse-response
- name: GetV1TimezoneResponse
  property_count: 2
  slug: mygeocode-get-v1-timezone-response
jsonld:
- class_count: 11
  name: Mygeocode Context
  property_count: 29
  slug: mygeocode-context
layout: provider
modified: '2026-11-15'
name: My Geocode
nav: Providers
network: true
overview: 'My Geocode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Geocoding, IP Lookup, Timezone, Elevation, and Postal Code.


  The My Geocode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  My Geocode''s developer surface includes authentication, signup flow, documentation, API reference, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: My Geocode Plans Pricing
  plan_count: 3
  slug: mygeocode-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 4
  name: My Geocode Rate Limits
  slug: mygeocode-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: My Geocode API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 2
  slug: mygeocode-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 41.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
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
  name: My Geocode Authentication
  slug: mygeocode-authentication
  summary_line: 8 schemes
- kind: domain-security
  name: My Geocode Domain Security
  slug: mygeocode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mygeocode
tags:
- Geocoding
- IP Lookup
- Timezone
- Elevation
- Postal Code
website: https://www.mygeocode.com/
---
