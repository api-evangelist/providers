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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/more-health/plans/more-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/more-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/more-health/rate-limits/more-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/more-health-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/more-health/security/more-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/more-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/more-health/security/more-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/more-health-domain-security.yml
- group: design
  href: https://artifacts.apis.io/more-health/conformance/more-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/more-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/more-health/llms/more-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/more-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://morehealth.com/en
- group: company
  title: ''
  type: About
  url: https://morehealth.com/en/our-story
- group: operate
  title: ''
  type: Support
  url: https://morehealth.com/en/form/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://morehealth.com/en/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morehealth.com/en/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morehealth.com/en/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://morehealth.com/en/cookie-policy
- group: auth
  title: ''
  type: Compliance
  url: https://morehealth.com/en/security
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/more-health
- group: other
  href: https://artifacts.apis.io/more-health/compliance/more-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/more-health-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/more-health/terms/more-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/more-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/more-health/privacy/more-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/more-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/more-health/eligibility/more-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/more-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/more-health/ai-preferences/more-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/more-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/more-health/data-license/more-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/more-health-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: MORE Health sells a cloud Physician Collaboration Platform to patients, employers and hospitals as an end-user product only — its 78-URL sitemap contains 26 marketing and policy pages per locale and not one developer, API, docs or status page, and api./developer./developers./docs./ app./portal./status./trust.morehealth.com all fail to resolve in DNS.
  evidence:
  - status: 200
    url: https://morehealth.com/sitemap.xml
  - status: 404
    url: https://morehealth.com/openapi.json
  - status: 404
    url: https://morehealth.com/llms.txt
  - status: 404
    url: https://morehealth.com/.well-known/agent-card.json
  - status: 404
    url: https://morehealth.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: MORE Health, Inc. is a global digital health company headquartered in San Mateo, California, with offices in Boston, Houston, New York, Beijing, Shanghai, Chengdu and Guangzhou. It provides expert medical second opinions and cross-border telemedicine through its proprietary, cloud-based Physician Collaboration Platform, which lets a patient's treating physician and an expert specialist jointly review medical history, hospital records, lab results, DICOM imaging, pathology imaging and genetic testing, and co-develop a diagnosis and treatment plan over HIPAA-compliant video conferencing with translation in 129 languages. Product lines include Expert Medical Opinion, MORE Health for Kids, employee benefits for self-insured groups, a Medical Travel Concierge, mental health, Prodigy Fertility and hospital solutions for health systems seeking international patient reach. The company states it serves 6.2 million members across six continents and that its platform is ISO 27001 certified
  and GDPR- and HIPAA-compliant. MORE Health publishes no public developer program, API reference, or machine-readable specification of any kind; the platform is sold to patients, employers and hospitals as an end-user product.
image: https://morehealth.com/brand/logo.png
layout: provider
modified: '2026-08-26'
name: MORE Health
nav: Providers
network: true
overview: 'MORE Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Telehealth.


  MORE Health''s developer surface includes support, FAQ, and 19 more developer resources.'
plans:
- name: MORE Health Plans Pricing
  plan_count: 0
  slug: more-health-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: MORE Health Rate Limits
  slug: more-health-rate-limits
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 17.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/more-health/more-health-2026-09-02T150632.png
security:
- kind: domain-security
  name: MORE Health Domain Security
  slug: more-health-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: MORE Health Trust Center
  slug: more-health-trust-center
  summary_line: HIPAA, GDPR, ISO 27001
slug: more-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Telehealth
- Second Opinion
- Medical Records
- Care Coordination
- Employee Benefits
- HIPAA
- Cross-Border Care
website: https://morehealth.com/en
---
