---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'API for UAS services including flight planning, real-time tracking, airspace restrictions and UTM coordination. Reference documentation requires a sign-in with an AirWise developer account; no public '
  name: airwiseOS API
  slug: airwiseos-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/airwise-solutions/security/airwise-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airwise-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airwisesolutions.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.airwisesolutions.app/
- group: agent
  href: https://artifacts.apis.io/airwise-solutions/llms/airwise-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airwise-solutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/airwise-solutions/well-known/airwise-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airwise-solutions-well-known.yml
- group: design
  href: https://artifacts.apis.io/airwise-solutions/conformance/airwise-solutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airwise-solutions-conformance.yml
- group: build
  href: https://artifacts.apis.io/airwise-solutions/packages/airwise-solutions-packages.yml
  title: ''
  type: Packages
  url: packages/airwise-solutions-packages.yml
- group: commercial
  href: https://artifacts.apis.io/airwise-solutions/plans/airwise-solutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airwise-solutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airwise-solutions/rate-limits/airwise-solutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airwise-solutions-rate-limits.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://airwisesolutions.com/cancel-your-subscription-or-delete-your-account-and-data/
- group: company
  title: ''
  type: Blog
  url: https://airwisesolutions.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://airwisesolutions.com/get-started/
- group: start
  title: ''
  type: Login
  url: https://flightmanager.airwisesolutions.app/index.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airwisesolutions.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airwisesolutions.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airwise-solutions/
- group: other
  title: ''
  type: X
  url: https://x.com/AirwiseSolution
- group: commercial
  href: https://artifacts.apis.io/airwise-solutions/terms/airwise-solutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airwise-solutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airwise-solutions/privacy/airwise-solutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airwise-solutions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airwise-solutions/eligibility/airwise-solutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airwise-solutions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/airwise-solutions/ai-preferences/airwise-solutions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/airwise-solutions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/airwise-solutions/data-license/airwise-solutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airwise-solutions-data-license.yml
coverage:
  checked: '2026-09-20'
  detail: The airwiseOS API reference at developer.airwisesolutions.app sits behind a Cognito sign-in restricted to AirWise developer-account groups, and api.airwisesolutions.app answers 403 Forbidden to every anonymous path, so no contract was saved.
  evidence:
  - status: 200
    url: https://developer.airwisesolutions.app/
  - status: 403
    url: https://developer.airwisesolutions.app/openapi.json
  - status: 403
    url: https://api.airwisesolutions.app/openapi.json
  - status: 200
    url: https://airwisesolutions.com/
  reason: customer-only-docs
  state: gated
created: '2026-09-20'
description: 'AirWise Solutions is a Tulsa, Oklahoma drone operations software company founded in 2021. Its airwiseOS platform covers the full mission lifecycle for public safety and critical infrastructure teams: pre-flight planning and FAA authorizations including LAANC, real-time in-flight airspace awareness fusing ADS-B, Remote ID, RF, radar and weather data, and post-flight data, analytics and compliance. Products include Flight Manager, Nexus and UASidekick. The airwiseOS API exposes flight planning, real-time tracking, airspace restrictions and UTM coordination, and its documentation sits behind a developer-account sign-in.'
image: https://airwisesolutions.com/wp-content/uploads/2026/05/Built-for-managing-energy-and-utilities.jpg
layout: provider
modified: '2026-09-20'
name: AirWise Solutions
nav: Providers
network: true
overview: 'AirWise Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, UAS, Aviation, and Airspace.


  AirWise Solutions'' developer surface includes engineering blog, support, and 20 more developer resources.'
plans:
- name: AirWise Solutions Plans Pricing
  plan_count: 0
  slug: airwise-solutions-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: AirWise Solutions Rate Limits
  slug: airwise-solutions-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 23.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.38
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 24.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airwise-solutions/airwise-solutions-2026-10-11T093454.png
security:
- kind: authentication
  name: AirWise Solutions Authentication
  slug: airwise-solutions-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AirWise Solutions Domain Security
  slug: airwise-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: airwise-solutions
tags:
- Company
- Drones
- UAS
- Aviation
- Airspace
- UTM
- Public Safety
- Critical Infrastructure
- Geospatial
website: https://airwisesolutions.com/
---
