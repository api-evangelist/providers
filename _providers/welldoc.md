---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/welldoc/security/welldoc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/welldoc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/welldoc/security/welldoc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/welldoc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/welldoc/security/welldoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welldoc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.welldoc.com/
- group: company
  title: ''
  type: About
  url: https://www.welldoc.com/welldoc-about-us
- group: other
  title: ''
  type: Features
  url: https://www.welldoc.com/platform
- group: company
  title: ''
  type: Partners
  url: https://www.welldoc.com/platform/partnering
- group: operate
  title: ''
  type: Support
  url: https://helpdesk.welldoc.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.welldoc.com/individuals/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.welldoc.com/news-events
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.welldoc.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.welldoc.com/terms
- group: operate
  title: ''
  type: ContactUs
  url: https://www.welldoc.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.welldoc.com/get-a-demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/welldoc-inc
- group: other
  title: ''
  type: X
  url: https://x.com/welldoc
- group: design
  href: https://artifacts.apis.io/welldoc/conformance/welldoc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/welldoc-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.welldoc.com/platform/security
- group: auth
  title: ''
  type: Security
  url: https://www.welldoc.com/platform/security
- group: agent
  href: https://artifacts.apis.io/welldoc/llms/welldoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/welldoc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/welldoc/plans/welldoc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/welldoc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/welldoc/rate-limits/welldoc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/welldoc-rate-limits.yml
- group: other
  title: ''
  type: Solutions
  url: https://www.welldoc.com/platform/solutions
- group: company
  title: ''
  type: Careers
  url: https://www.welldoc.com/careers/united-states
- group: other
  title: ''
  type: CaseStudies
  url: https://www.welldoc.com/resources
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/welldocinc/
- group: commercial
  href: https://artifacts.apis.io/welldoc/terms/welldoc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/welldoc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/welldoc/privacy/welldoc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/welldoc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/welldoc/compliance/welldoc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/welldoc-compliance.yml
- group: other
  href: https://artifacts.apis.io/welldoc/eligibility/welldoc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/welldoc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/welldoc/ai-preferences/welldoc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/welldoc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/welldoc/data-license/welldoc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/welldoc-data-license.yml
coverage:
  checked: '2026-09-04'
  detail: Welldoc markets SDK and API access on /platform/partnering — "we offer our capabilities, AI models, and data integration through your interface via SDK and API" — but its entire 367-URL sitemap contains no developer portal, API reference or spec, and every technical page terminates in a Get-a-Demo form.
  evidence:
  - status: 200
    url: https://www.welldoc.com/platform/partnering
  - status: 200
    url: https://www.welldoc.com/platform/solutions
  - status: 0
    url: https://developer.welldoc.com/
  - status: 0
    url: https://api.welldoc.com/
  - status: 404
    url: https://www.welldoc.com/openapi.json
  - status: 302
    url: https://helpdesk.welldoc.com/support/solutions
  reason: sales-gate
  state: gated
created: '2026-09-04'
description: Welldoc is a Columbia, Maryland digital health company whose FDA-cleared, AI-driven cardiometabolic care platform — best known through its BlueStar digital therapeutic for type 1 and type 2 diabetes — delivers personalized, real-time coaching and clinical decision support across 30+ chronic conditions including diabetes, hypertension, weight management and complex comorbid cardiometabolic disease. The platform ingests data from 400+ connected devices and data sources (blood glucose meters, CGMs, pharmacies, labs, activity trackers) and is sold to health plans, health systems, employers, life science companies, DMEs and medtech partners rather than to developers. Welldoc markets SDK and API access as a partnering option — "we offer our capabilities, AI models, and data integration through your interface via SDK and API" — but publishes no developer portal, API reference, or machine-readable contract; access is negotiated through a demo/partnering conversation.
image: https://cdn.prod.website-files.com/68ff656dfd889fd60fdf65a2/69172c699c1caf9d490535f3_Opengraph%20(1).png
layout: provider
modified: '2026-09-04'
name: Welldoc
nav: Providers
network: true
overview: 'Welldoc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthcare, Chronic Care Management, and Diabetes.


  Welldoc''s developer surface includes support, engineering blog, signup flow, and 29 more developer resources.'
plans:
- name: Welldoc Plans Pricing
  plan_count: 0
  slug: welldoc-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Welldoc Rate Limits
  slug: welldoc-rate-limits
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 12.1
      score: 23.7
      weight: 0.15
    base: 21.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 23.5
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
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/welldoc/welldoc-2026-10-11T194322.png
security:
- kind: domain-security
  name: Welldoc Domain Security
  slug: welldoc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Welldoc Vulnerability Disclosure
  slug: welldoc-vulnerability-disclosure
  summary_line: security.txt
- kind: trust-center
  name: Welldoc Trust Center
  slug: welldoc-trust-center
  summary_line: HITRUST r2, SOC 2 Type 2, MDSAP / ISO 13485, HIPAA, GDPR, FDA 510(k), CE Mark, Health Canada, DiMe Seal
slug: welldoc
tags:
- Company
- Digital Health
- Healthcare
- Chronic Care Management
- Diabetes
- Digital Therapeutics
- Cardiometabolic Health
- Artificial Intelligence
- Remote Patient Monitoring
- Medical Device Software
website: https://www.welldoc.com/
---
