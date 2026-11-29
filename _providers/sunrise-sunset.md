---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sunrise Sunset Agentic Access
  operation_count: 1
  slug: sunrise-sunset-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.sunrise-sunset.org
  baseurl_source: declared
  conformant_ops: 0
  description: The Json API from Sunrise Sunset — 1 operation(s) for json.
  name: Sunrise Sunset Json API
  slug: sunrise-sunset-json-api
artifact_total: 13
collections:
- collection_type: open
  name: Sunrise Sunset Json API
  slug: open-sunrise-sunset-json-api
common:
- group: agent
  href: https://artifacts.apis.io/sunrise-sunset/agentic-access/sunrise-sunset-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sunrise-sunset-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sunrise-sunset/security/sunrise-sunset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunrise-sunset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunrise-sunset.org/
- group: docs
  title: ''
  type: Documentation
  url: https://sunrise-sunset.org/api
- group: operate
  title: ''
  type: StatusPage
  url: https://apistatus.sunrise-sunset.org/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/sunrise-sunset/refs/heads/main/plans/sunrise-sunset-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/sunrise-sunset/refs/heads/main/rate-limits/sunrise-sunset-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/sunrise-sunset/refs/heads/main/finops/sunrise-sunset-finops.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sunrise-sunset.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunrise-sunset.org/privacy
- group: operate
  title: ''
  type: Contact
  url: https://sunrise-sunset.org/contact
- group: commercial
  href: https://artifacts.apis.io/sunrise-sunset/terms/sunrise-sunset-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sunrise-sunset-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sunrise-sunset/privacy/sunrise-sunset-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sunrise-sunset-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sunrise-sunset/eligibility/sunrise-sunset-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sunrise-sunset-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sunrise-sunset/ai-preferences/sunrise-sunset-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sunrise-sunset-ai-preferences.yml
created: '2026-06-13'
description: Free REST API providing sunrise, sunset, solar noon, day length, and civil, nautical, and astronomical twilight times for any geographic location and date. No API key or account required; attribution to sunrise-sunset.org is required. A single GET request to https://api.sunrise-sunset.org/json with a latitude, longitude, and optional date returns all solar time data for that location.
examples:
- key_count: 4
  name: Get Solar Times Formatted
  slug: get-solar-times-formatted
- key_count: 4
  name: Get Solar Times Iso8601
  slug: get-solar-times-iso8601
finops:
- has_sources: false
  method: generated
  name: Sunrise Sunset Finops
  primary_unit: ''
  service_category: ''
  slug: sunrise-sunset-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sunrise-sunset.png
json_schemas:
- name: SolarTimesResponse
  property_count: 3
  slug: solar-times-response
jsonld:
- class_count: 2
  name: Sunrise Sunset Context
  property_count: 16
  slug: sunrise-sunset-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.sunrise-sunset.org over HTTP; 2 tools listed.
  name: Sunrise Sunset MCP Server
  slug: sunrise-sunset
modified: '2026-06-13'
name: Sunrise Sunset
nav: Providers
network: true
overview: 'Sunrise Sunset publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Json API. Tagged areas include Sunrise, Sunset, Solar, Astronomy, and Twilight.


  The Sunrise Sunset catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sunrise Sunset''s developer surface includes documentation and 14 more developer resources.'
plans:
- name: Sunrise Sunset Plans Pricing
  plan_count: 1
  slug: sunrise-sunset-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Sunrise Sunset Rate Limits
  slug: sunrise-sunset-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sunrise Sunset — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sunrise-sunset-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 33.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.52
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 55.9
    developer_ergonomics: 9.5
    discoverability: 81.7
    operational_transparency: 14.3
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sunrise-sunset/sunrise-sunset-2026-06-20T194659.png
security:
- kind: domain-security
  name: Sunrise Sunset Domain Security
  slug: sunrise-sunset-domain-security
  summary_line: TLSv1.3
slug: sunrise-sunset
tags:
- Sunrise
- Sunset
- Solar
- Astronomy
- Twilight
- Weather
- Geolocation
- Free
website: https://sunrise-sunset.org/
---
