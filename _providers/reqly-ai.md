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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Reqly Places API Agentic Access
  operation_count: 4
  slug: reqly-ai-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.reqly.ai/v1/public
  baseurl_source: declared
  description: 'Read-only REST API for verified local businesses in the US and Canada: list verified places by city and category, list categories, and get one place''s hours, phone, address and verified answers, each '
  name: Reqly Places API
  slug: reqly-places-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/reqly-ai/agentic-access/reqly-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reqly-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/reqly-ai/rate-limits/reqly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reqly-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reqly-ai/plans/reqly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reqly-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reqly-ai/rules/reqly-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/reqly-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/reqly-ai/json-ld/reqly-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reqly-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/reqly-ai/vocabulary/reqly-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reqly-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reqly-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reqly-ai/data-model/reqly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reqly-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/reqly-ai/conventions/reqly-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reqly-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.reqly.ai/privacy.html
- group: design
  href: https://artifacts.apis.io/reqly-ai/errors/reqly-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/reqly-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/reqly-ai/errors/reqly-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reqly-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reqly-ai/conformance/reqly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reqly-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/reqly-ai/well-known/reqly-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reqly-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/reqly-ai/well-known/reqly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reqly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/reqly-ai/hosts/reqly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reqly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/reqly-ai/vendors/reqly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reqly-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reqly-ai/authentication/reqly-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reqly-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reqly-ai/security/reqly-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reqly-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reqly-ai/security/reqly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reqly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reqly.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.reqly.ai/api/places/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.reqly.ai/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.reqly.ai/guides/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reqly.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reqly.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.reqly.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reqly.ai/api/places/#terms
created: '2026-12-18'
description: 'Reqly runs Reqly (Talk to Places), a consumer app and website of verified local-business answers, and publishes the Reqly Places API: a read-only REST API over verified local businesses in the United States and Canada. Developers list verified places in a city (optionally by category) and fetch one place''s hours, phone, address and answers to common questions, each answer stamped with the month Reqly verified it. Records build on Overture Maps and Foursquare Open Source Places data, corrected and verified by Reqly. Access is by a free API key sent in the X-API-Key header; free for non-commercial use, commercial use needs a licence.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: ApiKey
  property_count: 4
  slug: reqly-ai-api-key
- name: Category
  property_count: 3
  slug: reqly-ai-category
- name: KeyRequest
  property_count: 1
  slug: reqly-ai-key-request
- name: PlaceList
  property_count: 5
  slug: reqly-ai-place-list
- name: Place
  property_count: 13
  slug: reqly-ai-place
jsonld:
- class_count: 10
  name: Reqly Ai Context
  property_count: 29
  slug: reqly-ai-context
layout: provider
modified: '2026-12-18'
name: Reqly Places API
nav: Providers
network: true
overview: 'Reqly Places API publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Reqly Places API. Tagged areas include Company, Local Business, Places, Business Listings, and Geospatial.


  The Reqly Places API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reqly Places API''s developer surface includes authentication, documentation, support, pricing, and 24 more developer resources.'
plans:
- name: Reqly Places API Plans Pricing
  plan_count: 2
  slug: reqly-ai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: Reqly Places API Rate Limits
  slug: reqly-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Reqly Places API API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: reqly-ai-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 15.1
      score: 30.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 36.6
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Reqly Places API Authentication
  slug: reqly-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Reqly Places API Domain Security
  slug: reqly-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Reqly Places API Vulnerability Disclosure
  slug: reqly-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: find-verified-place
  slug: reqly-ai-find-verified-place
  url: https://artifacts.apis.io/reqly-ai/skills/reqly-ai-find-verified-place.md
slug: reqly-ai
tags:
- Company
- Local Business
- Places
- Business Listings
- Geospatial
- Verified Data
- Read Only
website: https://www.reqly.ai
---
