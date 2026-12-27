---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/stroma-medical/security/stroma-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stroma-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stromamedical.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stromamedical.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stromamedical.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.stromamedical.com/contact/
- group: commercial
  href: https://artifacts.apis.io/stroma-medical/plans/stroma-medical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stroma-medical-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stroma-medical/rate-limits/stroma-medical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stroma-medical-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/stroma-medical/llms/stroma-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stroma-medical-llms.txt
- group: commercial
  href: https://artifacts.apis.io/stroma-medical/terms/stroma-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stroma-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stroma-medical/privacy/stroma-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stroma-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stroma-medical/eligibility/stroma-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stroma-medical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stroma-medical/ai-preferences/stroma-medical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stroma-medical-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stroma-medical/data-license/stroma-medical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stroma-medical-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Strōma Medical is a clinical-stage medical DEVICE company whose product is a laser handpiece and an in-office procedure licensed to ophthalmologists — its entire public presence is a six-page WordPress marketing site, and the only machine-readable thing served anywhere on it is the WordPress core /wp-json CMS default with zero published posts.
  evidence:
  - status: 404
    url: https://www.stromamedical.com/openapi.json
  - status: 404
    url: https://www.stromamedical.com/.well-known/api-catalog
  - status: 200
    url: https://www.stromamedical.com/sitemap.xml
  - status: <dns nxdomain>
    url: https://api.stromamedical.com/
  - status: 200
    url: https://www.stromamedical.com/wp-json
  reason: not-a-software-company
  state: none
created: '2026-08-29'
description: Strōma Medical Corporation is a clinical-stage medical device company headquartered in Irvine, California, developing the Strōma Laser System — a patented laser technology that permanently changes eye color by removing the thin layer of brown pigment on the anterior surface of the iris, revealing the underlying amber, hazel, grey, blue or green color beneath. The in-office procedure uses only topical anesthetic, takes under a minute per eye per treatment, and reveals its result over three to four weeks. Strōma licenses the system to refractive surgeons and LASIK-certified ophthalmologists rather than selling to consumers directly. The device is investigational and is not available for sale or use in the United States, and the company filed a voluntary Chapter 11, Subchapter V case in the U.S. Bankruptcy Court for the District of Delaware. Strōma publishes no developer program, no public API, no SDKs and no machine-readable API contract of any kind; its public web presence is
  a six-page WordPress marketing site.
layout: provider
modified: '2026-08-29'
name: Stroma Medical
nav: Providers
network: true
overview: 'Stroma Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Ophthalmology, and Laser Systems.


  Stroma Medical''s developer surface includes support and 12 more developer resources.'
plans:
- name: Stroma Medical Plans Pricing
  plan_count: 0
  slug: stroma-medical-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Stroma Medical Rate Limits
  slug: stroma-medical-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stroma-medical/stroma-medical-2026-09-02T161020.png
security:
- kind: domain-security
  name: Stroma Medical Domain Security
  slug: stroma-medical-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stroma-medical
tags:
- Company
- Medical Devices
- Healthcare
- Ophthalmology
- Laser Systems
- Clinical Stage
- Surgical Devices
- Life Sciences
website: https://www.stromamedical.com/
---
