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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/boston-scientific/security/boston-scientific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boston-scientific-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bos-sci
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boston-scientific
- group: company
  title: ''
  type: Website
  url: https://www.bostonscientific.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.bostonscientific.com/
- group: company
  title: ''
  type: Careers
  url: https://www.bostonscientific.com/en-US/careers.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.bostonscientific.com/content/dam/elabeling/crm/pr/359483-012_LATITUDE_CM_en_S.pdf
- group: operate
  title: ''
  type: Support
  url: https://www.bostonscientific.com/en-US/customer-service.html
- group: company
  title: ''
  type: Blog
  url: https://news.bostonscientific.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.bostonscientific.com/en-US/account/registration.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bostonscientific.com/en-US/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bostonscientific.com/en-US/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/boston-scientific/security/boston-scientific-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/boston-scientific-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boston-scientific/security/boston-scientific-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boston-scientific-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boston-scientific/conformance/boston-scientific-conformance.yml
  title: ''
  type: Compliance
  url: conformance/boston-scientific-conformance.yml
- group: design
  href: https://artifacts.apis.io/boston-scientific/conformance/boston-scientific-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boston-scientific-conformance.yml
- group: build
  href: https://artifacts.apis.io/boston-scientific/packages/boston-scientific-packages.yml
  title: ''
  type: Packages
  url: packages/boston-scientific-packages.yml
- group: design
  href: https://artifacts.apis.io/boston-scientific/components/boston-scientific-components.yml
  title: ''
  type: Components
  url: components/boston-scientific-components.yml
- group: operate
  href: https://artifacts.apis.io/boston-scientific/changelog/boston-scientific-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/boston-scientific-changelog.yml
- group: design
  href: https://artifacts.apis.io/boston-scientific/lifecycle/boston-scientific-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/boston-scientific-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/boston-scientific/plans/boston-scientific-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boston-scientific-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/boston-scientific/rate-limits/boston-scientific-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boston-scientific-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/boston-scientific/conventions/boston-scientific-conventions.yml
  title: ''
  type: Conventions
  url: conventions/boston-scientific-conventions.yml
- group: agent
  href: https://artifacts.apis.io/boston-scientific/llms/boston-scientific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boston-scientific-llms.txt
- group: commercial
  href: https://artifacts.apis.io/boston-scientific/terms/boston-scientific-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boston-scientific-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boston-scientific/privacy/boston-scientific-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boston-scientific-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boston-scientific/eligibility/boston-scientific-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boston-scientific-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boston-scientific/ai-preferences/boston-scientific-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boston-scientific-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boston-scientific/data-license/boston-scientific-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boston-scientific-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: Boston Scientific's only published integration contract — the LATITUDE Integration IDCO and HL7 Specifications, which pins HL7 v2.6 / IHE PCD-09 / ISO-IEEE 11073-10103:2014 by name — ships exclusively as a 7 MB PDF on the eLabeling CDN, with no OpenAPI, AsyncAPI or schema anywhere alongside it.
  evidence:
  - status: 200
    url: https://www.bostonscientific.com/content/dam/elabeling/crm/pr/359483-012_LATITUDE_CM_en_S.pdf
  - status: 404
    url: https://www.bostonscientific.com/openapi.json
  - status: 200
    url: https://cdx.bostonscientific.com/openapi.json
  - status: 404
    url: https://www.bostonscientific.com/.well-known/api-catalog
  reason: pdf-only-docs
  state: unreadable
created: '2026-03-21'
description: Boston Scientific is a global medical device manufacturer that develops, manufactures, and markets devices used in interventional medical specialties including interventional cardiology, cardiac rhythm management, electrophysiology, urology, pelvic health, endoscopy, neuromodulation, and peripheral interventions. The company advances science for life by transforming patient lives through innovative medical solutions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boston-scientific.png
layout: provider
modified: '2026-09-04'
name: Boston Scientific
nav: Providers
network: true
overview: 'Boston Scientific is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Digital Health, Cardiology, Urology, and Endoscopy.


  Boston Scientific''s developer surface includes documentation, support, engineering blog, signup flow, changelog, and 24 more developer resources.'
plans:
- name: Boston Scientific Plans Pricing
  plan_count: 0
  slug: boston-scientific-plans-pricing
press:
- date: ''
  title: Boston Scientific uses AI in medical tech for 9 years
  url: https://www.linkedin.com/posts/henson-sy-5295232_paid-program-how-ai-is-transforming-health-activity-7325902716625399808-Nhps
- date: ''
  title: How is AI Transforming Healthcare?
  url: https://news.bostonscientific.com/warren-wang-how-is-ai-transforming-healthcare
- date: ''
  title: Buy Boston Scientific Stock. It's a Way to Diversify From AI?
  url: https://www.barrons.com/articles/buy-boston-scientific-stock-price-pick-0001482400
- date: ''
  title: 'Boston Scientific''s AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/boston-scientific-ai-strategy-analysis-of-dominance-in-medical-technologies/
- date: ''
  title: Using AI to predict and prevent cardiac emergencies
  url: https://news.bostonscientific.com/ai-diagnostic-heart-failure-symptoms-arrythmia
random_paper: 3
rate_limits:
- limit_count: 0
  name: Boston Scientific Rate Limits
  slug: boston-scientific-rate-limits
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 12.1
      score: 31.0
      weight: 0.15
    base: 24.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.32
  coverage:
    artifact_dirs: 24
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 27.3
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
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boston-scientific/boston-scientific-2026-06-20T173616.png
security:
- kind: domain-security
  name: Boston Scientific Domain Security
  slug: boston-scientific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Boston Scientific Vulnerability Disclosure
  slug: boston-scientific-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Boston Scientific Trust Center
  slug: boston-scientific-trust-center
  summary_line: trust center published
slug: boston-scientific
tags:
- Medical Devices
- Digital Health
- Cardiology
- Urology
- Endoscopy
- Neuromodulation
- Fortune 500
website: https://www.bostonscientific.com
---
