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
  href: https://artifacts.apis.io/tava-health/security/tava-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tava-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tavahealth.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tavahealth.com/
- group: operate
  title: ''
  type: Support
  url: https://www.tavahealth.com/get-help
- group: company
  title: ''
  type: Blog
  url: https://www.tavahealth.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tava-health
- group: start
  title: ''
  type: SignUp
  url: https://care.tavahealth.com/signup
- group: start
  title: ''
  type: Login
  url: https://care.tavahealth.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tavahealth.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tavahealth.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://tavahealth.statuspage.io/
- group: design
  href: https://artifacts.apis.io/tava-health/lifecycle/tava-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tava-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tava-health/conformance/tava-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tava-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tava-health/conformance/tava-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/tava-health-conformance.yml
- group: build
  href: https://artifacts.apis.io/tava-health/packages/tava-health-packages.yml
  title: ''
  type: Packages
  url: packages/tava-health-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tava-health/plans/tava-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tava-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tava-health/rate-limits/tava-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tava-health-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/tava-health/llms/tava-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tava-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tava-health/terms/tava-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tava-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tava-health/privacy/tava-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tava-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tava-health/eligibility/tava-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tava-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tava-health/ai-preferences/tava-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tava-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tava-health/data-license/tava-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tava-health-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Tava Health's only developer documentation is the ReadMe.io hub titled "DirectCare by Tava Health" at docs.tavahealth.com, which is protected by a project-level password issued to contracted partners — every path, including /reference, /changelog and /sitemap.xml, returns 302 to /password?redirect=<path>, and a control probe of a path that does not exist returned the identical 302, confirming the gate is universal rather than a missing page.
  evidence:
  - status: 302
    url: https://docs.tavahealth.com/reference
  - status: 302
    url: https://docs.tavahealth.com/openapi.json
  - status: 302
    url: https://docs.tavahealth.com/zzz-does-not-exist-9182
  - status: 404
    url: https://www.tavahealth.com/openapi.json
  - status: 404
    url: https://www.tavahealth.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-29'
description: 'Tava Health, Inc. is a Utah-founded (2019) digital behavioral-health company that sells mental health care as an employer and health-plan benefit. Employers, health plans and provider groups contract with Tava; covered members are matched to a licensed therapist — typically within about twelve hours — and receive care over secure video or in person through a nationwide clinical network. Care is delivered by Tava Professionals, a set of state-level professional entities that act as the HIPAA covered entity, while Tava Health, Inc. operates the technology platform as their business associate. The platform runs as two portals: a client portal at care.tavahealth.com for members and a provider/administrative portal at app.tavahealth.com for therapists and plan administrators. Tava also runs DirectCare, a partner-facing product with its own developer hub at docs.tavahealth.com; that hub is a ReadMe.io site and is password-protected, so no public API reference, OpenAPI definition
  or other machine-readable contract is available at this time.'
image: https://cdn.prod.website-files.com/69b16eaa32e6453c489312a1/69b16eaa32e6453c489312ea_649c6f80719c67b8516a71ee_webclip.webp
layout: provider
modified: '2026-08-29'
name: Tava Health
nav: Providers
network: true
overview: 'Tava Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Behavioral Health, and Telehealth.


  Tava Health''s developer surface includes support, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: Tava Health Plans Pricing
  plan_count: 0
  slug: tava-health-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Tava Health Rate Limits
  slug: tava-health-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 17.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.67
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 17.7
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tava-health/tava-health-2026-09-02T162617.png
security:
- kind: domain-security
  name: Tava Health Domain Security
  slug: tava-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tava-health
tags:
- Company
- Healthcare
- Mental Health
- Behavioral Health
- Telehealth
- Employee Benefits
- Health Plans
- HIPAA
- Digital Health
- Care Delivery
website: https://www.tavahealth.com/
---
