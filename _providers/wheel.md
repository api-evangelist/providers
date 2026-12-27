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
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/wheel/rate-limits/wheel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wheel-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.wheel.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wheel.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://wheelhealth.statuspage.io/
- group: auth
  title: ''
  type: Compliance
  url: https://www.wheel.com/security-compliance
- group: auth
  href: https://artifacts.apis.io/wheel/security/wheel-trust-center.yml
  title: Security & Compliance
  type: TrustCenter
  url: security/wheel-trust-center.yml
- group: operate
  title: ''
  type: Support
  url: https://www.wheel.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wheel.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wheel.com/terms-of-use
- group: commercial
  title: API Terms of Use
  type: Legal
  url: https://www.wheel.com/api-terms-of-use
- group: auth
  href: https://artifacts.apis.io/wheel/security/wheel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wheel-domain-security.yml
- group: design
  href: https://artifacts.apis.io/wheel/lifecycle/wheel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wheel-lifecycle.yml
- group: start
  title: Wheel developer portal (password-protected, HTTP 401)
  type: DeveloperPortal
  url: https://developers.wheel.com/
- group: start
  title: ''
  type: Login
  url: https://clinicians.wheel.health
- group: design
  href: https://artifacts.apis.io/wheel/conformance/wheel-conformance.yml
  title: Compliance and standards posture
  type: Conformance
  url: conformance/wheel-conformance.yml
- group: build
  href: https://artifacts.apis.io/wheel/packages/wheel-packages.yml
  title: Client libraries (none published)
  type: Packages
  url: packages/wheel-packages.yml
- group: commercial
  href: https://artifacts.apis.io/wheel/plans/wheel-plans-pricing.yml
  title: Pricing posture (contact sales only)
  type: Plans
  url: plans/wheel-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wheel/llms/wheel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wheel-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wheel/terms/wheel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wheel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wheel/privacy/wheel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wheel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wheel/compliance/wheel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wheel-compliance.yml
- group: other
  href: https://artifacts.apis.io/wheel/eligibility/wheel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wheel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wheel/ai-preferences/wheel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wheel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wheel/data-license/wheel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wheel-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: Wheel's developer portal at developers.wheel.com is a Netlify site behind site-wide password protection that answers HTTP 401 "Password Protection" to every path — including /openapi.json, /llms.txt and /.well-known/* — and its API Terms of Use §3 require an approved organizational agreement before Access Credentials are issued, so the contract is unreadable without a signed customer relationship.
  evidence:
  - status: 401
    url: https://developers.wheel.com/
  - status: 401
    url: https://developers.wheel.com/openapi.json
  - status: 404
    url: https://api.wheel.health/openapi.json
  - status: 404
    url: https://www.wheel.com/.well-known/api-catalog
  - status: 200
    url: https://wheelhealth.statuspage.io/api/v2/summary.json
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Wheel is a healthcare technology company providing the infrastructure for modern telehealth. Its Wheel Horizon platform is a modular care-enablement system that combines a nationwide clinician network, evidence-based virtual care programs, and integrated clinical operations so digital health companies, health plans, retailers and pharmacies, and life-sciences organizations can launch and scale virtual care. Wheel also operates WheelX, an enterprise AI health exchange, and Connected Services for integration. Wheel exposes a partner API, governed by an API Terms of Use and gated behind an approval process; the platform is HIPAA compliant and maintains SOC 2 controls. Public API reference documentation, SDKs, and a developer portal are not published. Wheel was surfaced as a portfolio company of CRV.
image: https://www.wheel.com/apple-touch-icon.png
layout: provider
modified: '2026-08-15'
name: Wheel
nav: Providers
network: true
overview: 'Wheel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Virtual Care, and Digital Health.


  Wheel''s developer surface includes engineering blog, support, legal docs, and 21 more developer resources.'
plans:
- name: Wheel Plans Pricing
  plan_count: 0
  slug: wheel-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Wheel Rate Limits
  slug: wheel-rate-limits
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 24.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.36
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 25.4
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wheel/wheel-2026-09-02T170651.png
security:
- kind: domain-security
  name: Wheel Domain Security
  slug: wheel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wheel Trust Center
  slug: wheel-trust-center
  summary_line: SOC 2, HIPAA
slug: wheel
tags:
- Company
- Healthcare
- Telehealth
- Virtual Care
- Digital Health
- Clinician Network
- Care Enablement
- HIPAA
website: https://www.wheel.com/
---
