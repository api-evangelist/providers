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
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The first-party Mantra Health API. The host api.mantrahealth.com answers 200 with the plain-text banner "Mantra Health API" and exposes a GraphQL endpoint at /graphql that is served by Apollo Server (
  name: Mantra Health GraphQL API
  slug: mantra-health-graphql-api
- description: 'The public WordPress REST API (wp-json) of the Mantra Health website at mantrahealth.com: the route index of the site''s content management system, catalogued as one site surface rather than as separat'
  name: Mantra Health Website (WordPress REST)
  slug: mantrahealth-com-website-wordpress-rest
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/mantra-health/security/mantra-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mantra-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mantrahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://mantrahealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://mantrahealth.com/get-in-touch/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mantrahealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mantrahealth.com/terms-and-conditions/
- group: start
  title: ''
  type: Login
  url: https://hub.mantrahealth.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mantrahealth
- group: operate
  title: ''
  type: StatusPage
  url: https://mantrahealth.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/mantra-health/security/mantra-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mantra-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mantra-health/conformance/mantra-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/mantra-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/mantra-health/lifecycle/mantra-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mantra-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mantra-health/conformance/mantra-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mantra-health-conformance.yml
- group: operate
  href: https://artifacts.apis.io/mantra-health/rate-limits/mantra-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mantra-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mantra-health/plans/mantra-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mantra-health-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mantra-health/authentication/mantra-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mantra-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/mantra-health/conventions/mantra-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mantra-health-conventions.yml
- group: agent
  href: https://artifacts.apis.io/mantra-health/llms/mantra-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mantra-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mantra-health/terms/mantra-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mantra-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mantra-health/privacy/mantra-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mantra-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mantra-health/compliance/mantra-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mantra-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/mantra-health/eligibility/mantra-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mantra-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mantra-health/ai-preferences/mantra-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mantra-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mantra-health/data-license/mantra-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mantra-health-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Mantra Health demonstrably runs an API — api.mantrahealth.com answers 200 with the banner "Mantra Health API" and serves a live Apollo GraphQL endpoint, and the company status page lists API, SSO and 3rd Party Integrations components — but there is no developer portal, reference or spec anywhere on any host, GraphQL introspection is disabled so the schema returns GRAPHQL_VALIDATION_FAILED for every query outside an allowed set, and the site's only route to access is the institutional "Get in Touch" / "Get a quote" sales form.
  evidence:
  - status: 200
    url: https://api.mantrahealth.com/
  - status: 400
    url: https://api.mantrahealth.com/graphql
  - status: 404
    url: https://api.mantrahealth.com/openapi.json
  - status: 200
    url: https://mantrahealth.com/pricing/
  - status: 200
    url: https://mantrahealth.statuspage.io/api/v2/summary.json
  reason: sales-gate
  state: gated
created: '2026-08-25'
description: 'Mantra Health, Inc. is a New York-based digital mental health company that partners with colleges and universities to extend campus counseling centers with tele-mental health care. Its platform combines a partner clinic of licensed psychiatrists, therapists and wellness coaches with software used by students, campus staff and clinicians: the student-facing Mantra Hub, the Mantra Collaboration Portal used by campus counseling staff to co-manage care with Mantra providers, a provider portal, the Beacon offering, and ConnectNow 24/7 crisis and on-demand emotional support. Mantra operates a first-party API at api.mantrahealth.com backed by a GraphQL endpoint, and runs a public Atlassian status page whose components list an API, SSO and 3rd Party Integrations alongside the patient, provider, management and collaboration portals. Mantra publishes no public developer portal, API reference, SDK or machine-readable specification; the API is a customer/product surface reached through
  the campus contract rather than a self-serve developer program.'
image: https://i0.wp.com/mantrahealth.com/wp-content/uploads/2023/12/cropped-Mantra-Favicon.png?fit=192%2C192&ssl=1
layout: provider
modified: '2026-08-25'
name: Mantra Health
nav: Providers
network: true
overview: 'Mantra Health is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Telehealth, and Higher Education.


  Mantra Health''s developer surface includes engineering blog, support, authentication, and 21 more developer resources.'
plans:
- name: Mantra Health Plans Pricing
  plan_count: 0
  slug: mantra-health-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Mantra Health Rate Limits
  slug: mantra-health-rate-limits
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 25.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mantra-health/mantra-health-2026-09-02T150429.png
security:
- kind: authentication
  name: Mantra Health Authentication
  slug: mantra-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mantra Health Domain Security
  slug: mantra-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mantra Health Vulnerability Disclosure
  slug: mantra-health-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Mantra Health Trust Center
  slug: mantra-health-trust-center
  summary_line: HIPAA, SOC 2, SOC 1, TX-RAMP
slug: mantra-health
tags:
- Company
- Healthcare
- Mental Health
- Telehealth
- Higher Education
- Digital Health
- Patient Engagement
- HIPAA
- GraphQL
website: https://mantrahealth.com/
---
