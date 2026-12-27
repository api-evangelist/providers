---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 3 published API entries'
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
api_count: 3
apis:
- description: 'Amwell''s Converge platform REST APIs, which Amwell states leverage HL7 FHIR and single sign-on, let partners embed and orchestrate virtual care — urgent, scheduled, behavioral, and specialty visits — '
  name: Amwell Converge Platform API
  slug: amwell-converge-platform-api
- description: Amwell's embedded telehealth software development kits for iOS, Android, and web, enabling organizations to plug live virtual visits directly into their own consumer and clinical applications. The SDK
  name: Amwell Telehealth SDK
  slug: amwell-telehealth-sdk
- description: 'Amwell''s verified embedded-telehealth integration for Epic, delivered through the Epic App Orchard, and its embedded telehealth solution inside Oracle Cerner Millennium, both launching virtual visits '
  name: Amwell EHR Integration
  slug: amwell-ehr-integration
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/amwell/hosts/amwell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amwell-hosts.yml
- group: other
  href: https://artifacts.apis.io/amwell/vendors/amwell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amwell-vendors.yml
- group: build
  href: https://artifacts.apis.io/amwell/packages/amwell-packages.yml
  title: ''
  type: SDKs
  url: packages/amwell-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://business.amwell.com/about-us/news
- group: auth
  href: https://artifacts.apis.io/amwell/security/amwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amwell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amwell.com
- group: docs
  title: ''
  type: Documentation
  url: https://business.amwell.com/the-amwell-platform
- group: company
  title: ''
  type: Blog
  url: https://business.amwell.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.amwell.com
- group: design
  href: https://artifacts.apis.io/amwell/lifecycle/amwell-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amwell-lifecycle.yml
- group: operate
  title: ''
  type: Support
  url: https://business.amwell.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://business.amwell.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://business.amwell.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amwell
- group: auth
  href: https://artifacts.apis.io/amwell/authentication/amwell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amwell-authentication.yml
- group: design
  href: https://artifacts.apis.io/amwell/conformance/amwell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amwell-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://business.amwell.com/who-we-serve/government
- group: build
  href: https://artifacts.apis.io/amwell/packages/amwell-packages.yml
  title: ''
  type: Packages
  url: packages/amwell-packages.yml
- group: commercial
  href: https://artifacts.apis.io/amwell/plans/amwell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amwell-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amwell/rate-limits/amwell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amwell-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amwell/terms/amwell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amwell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amwell/privacy/amwell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amwell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amwell/compliance/amwell-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amwell-compliance.yml
- group: other
  href: https://artifacts.apis.io/amwell/eligibility/amwell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amwell-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amwell/ai-preferences/amwell-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amwell-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amwell/data-license/amwell-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amwell-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: Amwell publishes no developer surface at all — developers.amwell.com is a wildcard vhost that answers 200 with the consumer Amwell "Online Care" sign-up app for any subdomain, including ones that do not exist — and the only stated route to the Converge API and telehealth SDK is emailing SDK@americanwell.com or the partner contact form.
  evidence:
  - status: 200
    url: https://developers.amwell.com/
  - status: 200
    url: https://zzz-not-a-real-host-9x.amwell.com/
  - status: 404
    url: https://developers.amwell.com/openapi.json
  - status: 404
    url: https://business.amwell.com/pricing/
  reason: sales-gate
  state: gated
created: '2026-07-24'
description: Amwell (American Well) is a United States telehealth and hybrid-care technology company headquartered in Boston, Massachusetts, whose Converge platform delivers virtual and in-person care at scale for health systems, health plans, employers, and government programs. Amwell describes Converge as an open architecture whose APIs leverage HL7 FHIR and single sign-on, with embedded telehealth mobile and web SDKs (iOS, Android, web) so partners can plug urgent, scheduled, behavioral, and specialty virtual visits directly into their own consumer apps, patient portals, and clinical workflows. Amwell ships a verified embedded-telehealth integration with Epic through the Epic App Orchard and an embedded telehealth solution inside Oracle Cerner Millennium, and connects software-enabled Carepoint devices. Amwell publishes no public developer portal, API reference, or machine-readable specification of any kind — SDK and API access is arranged through a partner and sales conversation (SDK@americanwell.com),
  so the integration contract is not readable before a deal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-15'
name: Amwell
nav: Providers
network: true
overview: 'Amwell is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United States, Telehealth, Virtual Care, and FHIR.


  Amwell''s developer surface includes documentation, engineering blog, support, authentication, and 22 more developer resources.'
plans:
- name: Amwell Plans Pricing
  plan_count: 0
  slug: amwell-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Amwell Rate Limits
  slug: amwell-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 12.1
      score: 27.2
      weight: 0.15
    base: 25.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 26
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amwell/amwell-2026-07-25T200143.png
security:
- kind: authentication
  name: Amwell Authentication
  slug: amwell-authentication
  summary_line: oauth2/openIdConnect/saml · 4 schemes
- kind: domain-security
  name: Amwell Domain Security
  slug: amwell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amwell
tags:
- Healthcare
- United States
- Telehealth
- Virtual Care
- FHIR
- HL7
- Interoperability
- Electronic Health Records
- SDK
website: https://www.amwell.com
---
