---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
- description: The private integration API behind the SamaCare prior authorization platform, used for two-way exchange of patient demographic data, clinical documentation and prior authorization status between SamaC
  name: SamaCare Platform API
  slug: samacare-platform-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.samacare.com/
- group: operate
  title: ''
  type: Support
  url: https://help.samacare.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.samacare.com/
- group: company
  title: ''
  type: Blog
  url: https://samacare.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SamaCare
- group: start
  title: ''
  type: Login
  url: https://app.samacare.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://samacare.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://samacare.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/samacare/conformance/samacare-conformance.yml
  title: ''
  type: Compliance
  url: conformance/samacare-conformance.yml
- group: design
  href: https://artifacts.apis.io/samacare/conformance/samacare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samacare-conformance.yml
- group: agent
  href: https://artifacts.apis.io/samacare/llms/samacare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samacare-llms.txt
- group: build
  href: https://artifacts.apis.io/samacare/packages/samacare-packages.yml
  title: ''
  type: Packages
  url: packages/samacare-packages.yml
- group: auth
  href: https://artifacts.apis.io/samacare/authentication/samacare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/samacare-authentication.yml
- group: auth
  href: https://artifacts.apis.io/samacare/security/samacare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samacare-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/samacare/plans/samacare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samacare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/samacare/rate-limits/samacare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/samacare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/samacare/terms/samacare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/samacare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/samacare/privacy/samacare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/samacare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/samacare/eligibility/samacare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/samacare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/samacare/ai-preferences/samacare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/samacare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/samacare/data-license/samacare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/samacare-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'SamaCare runs a real platform API at api.samacare.com — an Express service that answers every single path, /docs, /openapi.json, /graphql and /.well-known/* included, with HTTP 401 and WWW-Authenticate: Bearer error="invalid_token" — but publishes no developer portal, no API reference and no OpenAPI anywhere; the sitemap has no developer URL and every product page ends in a "Request Access" / "Request Demo" CTA where a reference would be.'
  evidence:
  - status: 401
    url: https://api.samacare.com/openapi.json
  - status: 401
    url: https://api.samacare.com/graphql
  - status: 404
    url: https://www.samacare.com/openapi.json
  - status: 200
    url: https://www.samacare.com/sitemap.xml
  reason: sales-gate
  state: gated
created: '2026-08-26'
description: SamaCare operates a medical benefit prior authorization platform used by specialty practices in oncology, rheumatology, neurology, retina/ophthalmology and infusion care to submit, track and renew prior authorizations for provider-administered ("buy and bill") drugs across every payer in one place. The platform combines payer-specific form intelligence and auto-fill, human-in-the-loop AI, status tracking and expiration reminders with one-click re-authorization, and a market-access analytics layer that pharmaceutical manufacturers license for benchmark and patient-access insight. SamaCare states it has processed more than two million medical benefit prior authorizations representing over $6B in annual drug spend, and integrates into practice systems — NextGen Enterprise and ModMed EMRs among them — over an API-based two-way exchange of demographic data and clinical documentation. The platform API is served from api.samacare.com behind an OAuth 2.0 Bearer challenge and is arranged
  through EHR/RCM partnership rather than a public developer program; no public API reference, OpenAPI contract or self-serve key issuance is published.
image: https://cdn.prod.website-files.com/5ea98938698e3343f5ac98f0/69e7a448f55840e8a85dc35f_1200x630.png
layout: provider
modified: '2026-08-26'
name: SamaCare
nav: Providers
network: true
overview: 'SamaCare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Prior Authorization, Patient Access, and Specialty Pharmacy.


  SamaCare''s developer surface includes support, engineering blog, authentication, and 18 more developer resources.'
plans:
- name: SamaCare Plans Pricing
  plan_count: 0
  slug: samacare-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: SamaCare Rate Limits
  slug: samacare-rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 12.1
      score: 19.4
      weight: 0.15
    base: 21.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 22.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/samacare/samacare-2026-09-02T154333.png
security:
- kind: authentication
  name: SamaCare Authentication
  slug: samacare-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SamaCare Domain Security
  slug: samacare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: samacare
tags:
- Company
- Healthcare
- Prior Authorization
- Patient Access
- Specialty Pharmacy
- Life Sciences
- Electronic Health Records
- Revenue Cycle Management
- Market Access
- Artificial Intelligence
website: https://www.samacare.com/
---
