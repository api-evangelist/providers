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
- group: commercial
  href: https://artifacts.apis.io/brightspring-health-services/plans/brightspring-health-services-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brightspring-health-services-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brightspring-health-services/rate-limits/brightspring-health-services-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brightspring-health-services-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/brightspring-health-services/security/brightspring-health-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightspring-health-services-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brightspringhealth
- group: company
  title: ''
  type: Website
  url: https://www.brightspringhealth.com
- group: start
  title: ''
  type: EmployeePortal
  url: https://reach.brightspringhealth.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.brightspringhealth.com
- group: agent
  title: ''
  type: LlmsText
  url: https://brightspringhealth.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.brightspringhealth.com/feed/
- group: design
  href: https://artifacts.apis.io/brightspring-health-services/conformance/brightspring-health-services-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brightspring-health-services-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.brightspringhealth.com/compliance/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightspringhealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightspringhealth.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.brightspringhealth.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/brightspring-health-services/terms/brightspring-health-services-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightspring-health-services-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightspring-health-services/privacy/brightspring-health-services-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightspring-health-services-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightspring-health-services/eligibility/brightspring-health-services-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightspring-health-services-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brightspring-health-services/ai-preferences/brightspring-health-services-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brightspring-health-services-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brightspring-health-services/data-license/brightspring-health-services-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brightspring-health-services-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: BrightSpring's entire 633-URL corporate sitemap carries no developer, API or docs section, no api./developer./portal./fhir. subdomain resolves on brightspringhealth.com or pharmerica.com, and the one integration page any BrightSpring brand publishes (pharmerica.com/pccapi/) describes PharMerica CONSUMING PointClickCare's API rather than shipping one of its own.
  evidence:
  - status: 404
    url: https://www.brightspringhealth.com/openapi.json
  - status: 404
    url: https://www.brightspringhealth.com/.well-known/api-catalog
  - status: 200
    url: https://www.brightspringhealth.com/sitemap_index.xml
  - status: 200
    url: https://pharmerica.com/pccapi/
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: 'BrightSpring Health Services is a leading Fortune 500 provider of comprehensive home and community-based health services for complex populations. The company operates across three primary service lines: Provider Services (home health, rehabilitation, neurorehabilitation, personal care), Pharmacy Services (specialty infusion, home and community-based pharmacy dispensing over 40 million prescriptions annually), and Managed Care (home-based primary care with demonstrated 44% reduction in hospitalizations). BrightSpring operates multiple clinical brands including Adoration Home Health, Amerita specialty infusion, and All Ways Caring.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brightspring-health-services.png
layout: provider
modified: '2026-09-04'
name: BrightSpring Health Services
nav: Providers
network: true
overview: 'BrightSpring Health Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Care, Healthcare, Pharmacy, Rehabilitation, and Managed Care.


  BrightSpring Health Services'' developer surface includes engineering blog, support, and 17 more developer resources.'
plans:
- name: BrightSpring Health Services Plans Pricing
  plan_count: 0
  slug: brightspring-health-services-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: BrightSpring Health Services Rate Limits
  slug: brightspring-health-services-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.4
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightspring-health-services/brightspring-health-services-2026-06-20T173702.png
security:
- kind: domain-security
  name: BrightSpring Health Services Domain Security
  slug: brightspring-health-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightspring-health-services
tags:
- Home Care
- Healthcare
- Pharmacy
- Rehabilitation
- Managed Care
- Fortune 500
website: https://www.brightspringhealth.com
---
