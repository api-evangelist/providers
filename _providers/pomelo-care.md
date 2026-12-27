---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.pomelocare.com
- group: company
  title: ''
  type: Blog
  url: https://www.pomelocare.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pomelocare.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pomelocare.com/terms-of-service
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.pomelocare.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/pomelo-care/well-known/pomelo-care-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pomelo-care-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pomelo-care/security/pomelo-care-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pomelo-care-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pomelocare.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/pomelo-care/security/pomelo-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pomelo-care-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pomelo-care/terms/pomelo-care-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pomelo-care-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pomelo-care/privacy/pomelo-care-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pomelo-care-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pomelo-care/eligibility/pomelo-care-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pomelo-care-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pomelo-care/ai-preferences/pomelo-care-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pomelo-care-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pomelo-care/data-license/pomelo-care-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pomelo-care-data-license.yml
created: '2026-07-17'
description: Pomelo Care is a value-based virtual healthcare company delivering 24/7 clinician-led care for women and children across fertility and preconception, prenatal and postpartum, pediatric and NICU, and midlife and menopause health. Operating as a telehealth platform contracted with employers and health plans, Pomelo pairs licensed clinicians, doulas, and care teams with remote monitoring to close the gaps between doctor visits, reduce NICU admissions, and improve maternal and infant outcomes. The company reports covering 25 million lives across all 50 states and raised a $92M Series C at a $1.7B valuation. Pomelo Care is a patient-, employer-, and payer-facing platform and does not currently publish a public developer API, SDK, or developer portal; it was surfaced as a portfolio company of a16z and First Round Capital and profiled in the API Evangelist network for company-level discovery and monitoring.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pomelo-care.png
layout: provider
modified: '2026-07-20'
name: Pomelo Care
nav: Providers
network: true
overview: 'Pomelo Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Maternity, and Pediatrics.


  Pomelo Care''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 13.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pomelo-care/pomelo-care-2026-09-02T151717.png
security:
- kind: domain-security
  name: Pomelo Care Domain Security
  slug: pomelo-care-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pomelo Care Vulnerability Disclosure
  slug: pomelo-care-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pomelo-care
tags:
- Company
- Healthcare
- Telehealth
- Maternity
- Pediatrics
- Women's Health
- Virtual Care
- Value-Based Care
- Digital Health
website: https://www.pomelocare.com
---
