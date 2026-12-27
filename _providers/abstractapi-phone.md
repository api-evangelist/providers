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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Abstract API Phone Validation Agentic Access
  operation_count: 1
  slug: abstractapi-phone-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://phonevalidation.abstractapi.com/v1
  baseurl_source: declared
  description: Validate and verify a phone number and return carrier, line type, and location.
  name: Abstract API Phone Validation Phone Validation API
  slug: abstractapi-phone-phone-validation-api
artifact_total: 10
collections:
- collection_type: open
  name: Abstract API Phone Validation API
  slug: open-abstractapi-phone-phone-validation-api
- collection_type: open
  name: Abstract API Phone Validation
  slug: open-abstractapi-phone
common:
- group: agent
  href: https://artifacts.apis.io/abstractapi-phone/agentic-access/abstractapi-phone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/abstractapi-phone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/abstractapi-phone/security/abstractapi-phone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abstractapi-phone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/abstractapi-phone/authentication/abstractapi-phone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/abstractapi-phone-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/abstractapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abstract-api
- group: company
  title: ''
  type: Website
  url: https://www.abstractapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.abstractapi.com/api/phone-validation-api
- group: commercial
  href: https://artifacts.apis.io/abstractapi-phone/plans/abstractapi-phone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/abstractapi-phone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/abstractapi-phone/rate-limits/abstractapi-phone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/abstractapi-phone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/abstractapi-phone/finops/abstractapi-phone-finops.yml
  title: ''
  type: FinOps
  url: finops/abstractapi-phone-finops.yml
created: '2026-07-12'
description: Abstract API's Phone Number Validation & Verification API validates and verifies a phone number in a single REST request. Given a number (ideally in E.164 format) it returns whether the number is valid, its local and international formats, the country, the registered location, the line type (mobile, landline, VoIP, and more), and the carrier - useful for form validation, lead scoring, fraud prevention, and cleaning phone data. The endpoint is a single authenticated GET call with the API key passed as a query parameter, and Abstract offers a free tier alongside paid plans. Phone Validation is one product in the broader Abstract API suite, which also includes email validation, IP geolocation, company enrichment, and other data APIs; each product has its own host and its own API key.
finops:
- has_sources: true
  method: generated
  name: Abstract API Phone Validation Finops
  primary_unit: ''
  service_category: Data Validation and Enrichment
  slug: abstractapi-phone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/abstractapi-phone.png
layout: provider
modified: '2026-07-12'
name: Abstract API Phone Validation
nav: Providers
network: true
overview: 'Abstract API Phone Validation publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Phone Validation API. Tagged areas include Number Verification, Phone Validation, Phone Numbers, Phone Number Lookup, and Verification.


  The Abstract API Phone Validation catalog on APIs.io includes 1 Spectral governance ruleset.


  Abstract API Phone Validation''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Abstract API Phone Validation Plans Pricing
  plan_count: 3
  slug: abstractapi-phone-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Abstract API Phone Validation Rate Limits
  slug: abstractapi-phone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Abstract API Phone Validation API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: abstractapi-phone-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 20.4
      score: 4.8
      weight: 0.15
    base: 30.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 27.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/abstractapi-phone/abstractapi-phone-2026-07-25T181408.png
security:
- kind: authentication
  name: Abstract API Phone Validation Authentication
  slug: abstractapi-phone-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Abstract API Phone Validation Domain Security
  slug: abstractapi-phone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: abstractapi-phone
tags:
- Number Verification
- Phone Validation
- Phone Numbers
- Phone Number Lookup
- Verification
- Carrier Lookup
- Line Type
- Data Validation
website: https://www.abstractapi.com
---
