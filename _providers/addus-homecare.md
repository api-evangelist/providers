---
access_model:
  confidence: high
  label: No public API to access
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - contract-discovery
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://addus.com/
- group: company
  title: ''
  type: About
  url: https://addus.com/why-addus/
- group: other
  title: ''
  type: Team
  url: https://addus.com/team/
- group: operate
  title: ''
  type: Support
  url: https://addus.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://addus.com/careers/
- group: other
  title: ''
  type: Locations
  url: https://addus.com/locations/
- group: company
  title: ''
  type: Blog
  url: https://addus.com/blog/
- group: company
  title: ''
  type: BlogFeeds
  url: https://addus.com/feed/
- group: company
  title: ''
  type: Investors
  url: https://addus.gcs-web.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://addus.gcs-web.com/news-releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://addus.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://addus.com/privacy-policy/
- group: other
  title: ''
  type: DataRights
  url: https://addus.com/data-rights-request/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/addus-homecare-inc
- group: auth
  href: https://artifacts.apis.io/addus-homecare/security/addus-homecare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/addus-homecare-domain-security.yml
- group: design
  href: https://artifacts.apis.io/addus-homecare/conformance/addus-homecare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/addus-homecare-conformance.yml
- group: build
  href: https://artifacts.apis.io/addus-homecare/packages/addus-homecare-packages.yml
  title: ''
  type: Packages
  url: packages/addus-homecare-packages.yml
- group: agent
  href: https://artifacts.apis.io/addus-homecare/llms/addus-homecare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/addus-homecare-llms.txt
- group: commercial
  href: https://artifacts.apis.io/addus-homecare/plans/addus-homecare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/addus-homecare-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/addus-homecare/rate-limits/addus-homecare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/addus-homecare-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/addus-homecare/finops/addus-homecare-finops.yml
  title: ''
  type: FinOps
  url: finops/addus-homecare-finops.yml
- group: commercial
  href: https://artifacts.apis.io/addus-homecare/terms/addus-homecare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/addus-homecare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/addus-homecare/privacy/addus-homecare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/addus-homecare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/addus-homecare/eligibility/addus-homecare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/addus-homecare-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/addus-homecare/data-license/addus-homecare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/addus-homecare-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: Addus HomeCare delivers personal care, home health and hospice in the home and bills Medicaid and Medicare payers for it, so there is no product to expose as an API; the two hosts a prior profile listed, api.addus.com and developer.addus.com, return NXDOMAIN with no A record and no CNAME, and addus.com is a WordPress marketing site whose only JSON endpoint is WordPress core at /wp-json/, closed with 401 rest_not_logged_in.
  evidence:
  - status: 0
    url: https://api.addus.com/
  - status: 0
    url: https://developer.addus.com/docs
  - status: 404
    url: https://addus.com/openapi.json
  - status: 404
    url: https://addus.com/llms.txt
  - status: 404
    url: https://addus.com/.well-known/agent-card.json
  - status: 404
    url: https://addus.com/.well-known/api-catalog
  - status: 404
    url: https://addus.com/graphql
  - status: 401
    url: https://addus.com/wp-json/wp/v2
  reason: not-a-software-company
  state: none
created: '2026-04-19'
description: 'Addus HomeCare Corporation (NASDAQ: ADUS) is a US provider of personal care, home health and hospice services delivered in the home and community, headquartered at 6303 Cowboys Way, Frisco, Texas. It serves consumers across roughly three dozen states through a large field workforce of caregivers, nurses and therapists, with revenue coming predominantly from Medicaid and Medicaid-managed-care programs, Medicare and managed-care payers rather than from software. Addus is a care-delivery organization, not a software vendor: contract discovery on 2026-08-30 found no developer program, no public API, no SDK, no published package on any registry and no machine-readable contract of any kind. Its clinical and operational systems are supplied by partners — Homecare Homebase for the home-based care platform under a joint development agreement announced in April 2021, and CellTrak for Electronic Visit Verification — and any system-to-system exchange (HL7, payer X12 EDI, state EVV aggregators)
  is scoped by partner contract rather than by a public developer portal. Two earlier hosts on this profile, api.addus.com and developer.addus.com, were probed and do not resolve; they have been removed.'
finops:
- has_sources: true
  method: generated
  name: Addus HomeCare Finops
  primary_unit: ''
  service_category: Home Care / Hospice / Home Health Services
  slug: addus-homecare-finops
  template: false
image: /assets/icons/addus-homecare.png
layout: provider
modified: '2026-08-30'
name: Addus HomeCare
nav: Providers
network: true
overview: 'Addus HomeCare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Care, Hospice, Personal Care, and Healthcare Services.


  Addus HomeCare''s developer surface includes support, engineering blog, and 23 more developer resources.'
plans:
- name: Addus HomeCare Plans Pricing
  plan_count: 0
  slug: addus-homecare-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Addus HomeCare Rate Limits
  slug: addus-homecare-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 14.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.45
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/addus-homecare/addus-homecare-2026-06-20T164631.png
security:
- kind: domain-security
  name: Addus HomeCare Domain Security
  slug: addus-homecare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: addus-homecare
tags:
- Company
- Home Care
- Hospice
- Personal Care
- Healthcare Services
- Health
- Care Delivery
- Home and Community Based Services
- Fortune 1000
- Texas
website: https://addus.com/
---
