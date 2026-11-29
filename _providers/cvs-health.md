---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: CVS Health does not publish a unified public REST API or developer portal. Pharmacy, PBM, and Aetna integrations are conducted via contracted partner channels using industry-standard rails such as NCP
  name: CVS Health Partner Integrations
  slug: partner-integrations
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/cvs-health/plans/cvs-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cvs-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cvs-health/rate-limits/cvs-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cvs-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cvs-health/finops/cvs-health-finops.yml
  title: ''
  type: FinOps
  url: finops/cvs-health-finops.yml
- group: auth
  href: https://artifacts.apis.io/cvs-health/security/cvs-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cvs-health-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cvs-health
- group: company
  title: ''
  type: Website
  url: https://www.cvshealth.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.cvshealth.com/about
- group: other
  title: ''
  type: BusinessStrategy
  url: https://www.cvshealth.com/about/business-strategy.html
- group: other
  title: ''
  type: DigitalHealth
  url: https://www.cvshealth.com/social-responsibility/digital-health
- group: other
  title: ''
  type: CVSPharmacy
  url: https://www.cvs.com/
- group: other
  title: ''
  type: Caremark
  url: https://www.caremark.com/
- group: other
  title: ''
  type: Aetna
  url: https://www.aetna.com/
- group: build
  title: ''
  type: MinuteClinic
  url: https://www.cvs.com/minuteclinic/
- group: other
  title: ''
  type: OakStreetHealth
  url: https://www.oakstreethealth.com/
- group: other
  title: ''
  type: SignifyHealth
  url: https://www.signifyhealth.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cvshealth.com/news
- group: company
  title: ''
  type: Careers
  url: https://jobs.cvshealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cvshealth.com/legal/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cvshealth.com/legal/terms-of-use.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cvs-health/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/CVSHealth
created: '2026-03-21'
description: CVS Health is a Fortune 50 healthcare services and retail pharmacy company. Its core operating units include CVS Pharmacy (retail pharmacy and mail-order), CVS Caremark (pharmacy benefit management / PBM), Aetna (health insurance, Medicare, Medicaid, dental and vision), MinuteClinic (walk-in clinics), Oak Street Health (primary care for Medicare patients), and Signify Health (in-home health evaluations). CVS Health does not currently operate a public developer portal or generally available REST API. Programmatic integrations with CVS Pharmacy, Caremark, and Aetna are typically established through business partnership agreements, EDI / NCPDP pharmacy networks, and HIPAA-aligned interoperability channels (e.g., FHIR endpoints exposed to qualifying healthcare partners under regulatory mandates such as the CMS Interoperability Rule). Developer-facing artifacts in this index are limited to public marketing, corporate, and digital health references.
finops:
- has_sources: true
  method: generated
  name: CVS Health Finops
  primary_unit: ''
  service_category: Healthcare
  slug: cvs-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cvs-health.png
layout: provider
modified: '2026-04-28'
name: CVS Health
nav: Providers
network: true
overview: CVS Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aetna, Caremark, CVS Pharmacy, Digital Health, and FHIR.
plans:
- name: CVS Health Plans Pricing
  plan_count: 2
  slug: cvs-health-plans-pricing
press:
- date: ''
  title: CVS Health News and Press Releases
  url: https://www.prnewswire.com/news/cvs-health/
- date: ''
  title: CVS Health and Google have partnered to use artificial ...
  url: https://www.facebook.com/forbes/posts/cvs-health-and-google-have-partnered-to-use-artificial-intelligence-and-related-/1299449658711688/
- date: ''
  title: CVS Health and Google Cloud announce new strategic ...
  url: https://www.cvshealth.com/news/company-news/cvs-health-and-google-cloud-announce-new-strategic-partnership.html
- date: ''
  title: Improving health plan member experiences with AI
  url: https://www.cvshealth.com/news/innovation/improving-health-plan-member-experiences-with-ai.html
- date: ''
  title: Aetna Launches New AI and Digital Tools to Improve ...
  url: https://www.cvshealth.com/news/innovation/aetna-launches-new-ai-and-digital-tools-to-improve-access-and-care.html
random_paper: 19
rate_limits:
- limit_count: 2
  name: CVS Health Rate Limits
  slug: cvs-health-rate-limits
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 8.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cvs-health/cvs-health-2026-06-20T175405.png
security:
- kind: domain-security
  name: CVS Health Domain Security
  slug: cvs-health-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cvs-health
tags:
- Aetna
- Caremark
- CVS Pharmacy
- Digital Health
- FHIR
- Health Insurance
- Healthcare
- HIPAA
- Interoperability
- Medicare
- Minute Clinic
- Oak Street Health
- Pharmacy
- Pharmacy Benefits Management
- Prescriptions
- Retail Pharmacy
- Signify Health
- Fortune 100
website: https://www.cvshealth.com/
---
