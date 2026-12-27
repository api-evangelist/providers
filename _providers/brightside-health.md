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
  href: https://artifacts.apis.io/brightside-health/plans/brightside-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brightside-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brightside-health/rate-limits/brightside-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brightside-health-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.brightside.com/feed/
- group: auth
  href: https://artifacts.apis.io/brightside-health/security/brightside-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightside-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightside.com/
- group: company
  title: ''
  type: About
  url: https://www.brightside.com/about/
- group: operate
  title: ''
  type: Support
  url: https://www.brightside.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.brightside.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.brightside.com/blog/
- group: company
  title: ''
  type: Press
  url: https://www.brightside.com/press-releases/
- group: company
  title: ''
  type: Partners
  url: https://www.brightside.com/partners/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brightside.com/online-care-affordable/
- group: start
  title: ''
  type: SignUp
  url: https://app.brightside.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightside.com/tou/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightside.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brightsidehealth
- group: auth
  title: ''
  type: Compliance
  url: https://www.brightside.com/about/
- group: agent
  href: https://artifacts.apis.io/brightside-health/llms/brightside-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightside-health-llms.txt
- group: design
  href: https://artifacts.apis.io/brightside-health/conformance/brightside-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brightside-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/brightside-health/conventions/brightside-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brightside-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/brightside-health/lifecycle/brightside-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brightside-health-lifecycle.yml
- group: company
  title: ''
  type: Careers
  url: https://www.brightside.com/careers/
- group: commercial
  href: https://artifacts.apis.io/brightside-health/terms/brightside-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightside-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightside-health/privacy/brightside-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightside-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightside-health/compliance/brightside-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brightside-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/brightside-health/eligibility/brightside-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightside-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brightside-health/ai-preferences/brightside-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brightside-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brightside-health/data-license/brightside-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brightside-health-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: Brightside Health markets a real programmatic surface to health systems — "Integration with your EHR for seamless discharge planning", "ADT notifications" and a Patient Referral Portal — but the only route to it is a "Contact our Partnership Team / Get in touch" form; the 2026-08-15 sweep confirmed api.brightside.com IS a live versioned Rails REST API whose /v1/ and /api/v1/ paths reach the origin (JSON envelope {"errors":["Record not found"]}) while every other path is held behind a Cloudflare bot challenge, and no route index, schema, docs or specification endpoint exists on it — the only public machine-readable surface on any Brightside host is the marketing site's WordPress REST index at /wp-json/, which is CMS boilerplate, not a product API.
  evidence:
  - status: 200
    url: https://www.brightside.com/partners/health-systems/
  - status: 404
    url: https://api.brightside.com/v1/openapi.json
  - status: 403
    url: https://api.brightside.com/openapi.json
  - status: 200
    url: https://www.brightside.com/wp-json/
  - status: 404
    url: https://www.brightside.com/developers/
  - status: 0
    url: https://developer.brightside.com/
  - status: 200
    url: https://www.brightside.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-08-08'
description: Brightside Health is a U.S. national telehealth provider of evidence-based psychiatry (medication management) and therapy for people aged 13 and older, founded in 2017 and headquartered in San Francisco. It treats the full acuity spectrum — depression, anxiety, bipolar and mood disorders, OCD, PTSD, ADHD, insomnia, substance and alcohol use disorder, and behavioral addictions — using measurement-based care (PHQ-9/GAD-7 tracking) and precision prescribing, and runs virtual Intensive Outpatient Programs plus an evidence-based Suicide Prevention Program (Crisis Care) for elevated suicide risk. Care is delivered in all 50 states, in-network with Aetna, Cigna, Optum/UnitedHealthcare, Blue Cross Blue Shield, Ambetter, Medicare and Medicaid, alongside self-pay. The platform is HIPAA compliant and has earned HITRUST Certified status for information security. Brightside sells to health plans, health systems and medical groups with EHR integration, ADT notifications and a patient referral
  portal, but publishes no public developer program, API reference or machine-readable specification — partner integration is arranged through its partnerships team.
image: https://www.brightside.com/wp-content/uploads/2023/05/social-share-banner.png
layout: provider
modified: '2026-10-06'
name: Brightside Health
nav: Providers
network: true
overview: 'Brightside Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telehealth, Mental Health, Behavioral Health, Psychiatry, and Therapy.


  Brightside Health''s developer surface includes support, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Brightside Health Plans Pricing
  plan_count: 0
  slug: brightside-health-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Brightside Health Rate Limits
  slug: brightside-health-rate-limits
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.6
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.6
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightside-health/brightside-health-2026-09-02T144949.png
security:
- kind: domain-security
  name: Brightside Health Domain Security
  slug: brightside-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brightside-health
tags:
- Telehealth
- Mental Health
- Behavioral Health
- Psychiatry
- Therapy
- Digital Health
- Healthcare
- Medication Management
- Substance Use Disorder
- Suicide Prevention
- Health Plans
website: https://www.brightside.com/
---
