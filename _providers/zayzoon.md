---
access_model:
  confidence: medium
  label: Free · Requires approval
  onboarding: approval
  pricing: free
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
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zayzoon.com/usaterms
- group: company
  title: ZayZoon
  type: Website
  url: https://www.zayzoon.com/
- group: start
  title: Sign Up
  type: SignUp
  url: https://app.zayzoon.com/customers/sign_up
- group: start
  title: Log In
  type: Login
  url: https://app.zayzoon.com/customers/sign_in
- group: operate
  title: Employer Help Center
  type: Support
  url: https://www.zayzoon.com/employer/help-center
- group: company
  title: ZayZoon Blog
  type: Blog
  url: https://www.zayzoon.com/blog
- group: company
  title: ZayZoon Blog RSS
  type: BlogRSS
  url: https://www.zayzoon.com/blog/rss.xml
- group: company
  title: Newsroom
  type: Newsroom
  url: https://www.zayzoon.com/press
- group: commercial
  title: USA Terms of Service
  type: TermsOfService
  url: https://www.zayzoon.com/usaterms
- group: commercial
  title: USA Privacy Policy
  type: PrivacyPolicy
  url: https://www.zayzoon.com/usaprivacy
- group: auth
  title: ZayZoon Security Program
  type: Security
  url: https://www.zayzoon.com/security
- group: auth
  href: https://artifacts.apis.io/zayzoon/security/zayzoon-trust-center.yml
  title: ZayZoon Trust Center (Vanta)
  type: TrustCenter
  url: security/zayzoon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zayzoon/conformance/zayzoon-conformance.yml
  title: Compliance and Standards Conformance
  type: Compliance
  url: conformance/zayzoon-conformance.yml
- group: design
  href: https://artifacts.apis.io/zayzoon/conformance/zayzoon-conformance.yml
  title: Conformance Assertions
  type: Conformance
  url: conformance/zayzoon-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zayzoon/security/zayzoon-vulnerability-disclosure.yml
  title: Vulnerability Disclosure
  type: VulnerabilityDisclosure
  url: security/zayzoon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zayzoon/security/zayzoon-domain-security.yml
  title: Domain Security Probe
  type: DomainSecurity
  url: security/zayzoon-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zayzoon/plans/zayzoon-plans-pricing.yml
  title: Fees and Pricing
  type: Plans
  url: plans/zayzoon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zayzoon/rate-limits/zayzoon-rate-limits.yml
  title: Rate Limits
  type: RateLimits
  url: rate-limits/zayzoon-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/zayzoon/packages/zayzoon-packages.yml
  title: Client Packages and SDKs
  type: Packages
  url: packages/zayzoon-packages.yml
- group: agent
  href: https://artifacts.apis.io/zayzoon/llms/zayzoon-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/zayzoon-llms.txt
- group: commercial
  href: https://artifacts.apis.io/zayzoon/terms/zayzoon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zayzoon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zayzoon/privacy/zayzoon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zayzoon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zayzoon/compliance/zayzoon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zayzoon-compliance.yml
- group: other
  href: https://artifacts.apis.io/zayzoon/eligibility/zayzoon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zayzoon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zayzoon/ai-preferences/zayzoon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zayzoon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zayzoon/data-license/zayzoon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zayzoon-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: 'ZayZoon runs a real partner API — api.zayzoon.com resolves and its payroll/HCM integrations are marketed on its own partner pages — but the only published route to it is the "Partner with ZayZoon" inquiry form; there is no developer portal, no API reference and no machine-readable contract on any ZayZoon host, and the API host itself serves robots.txt "Disallow: /" and redirects anonymous requests to a customer sign-in page.'
  evidence:
  - status: 404
    url: https://api.zayzoon.com/
  - status: 404
    url: https://api.zayzoon.com/openapi.json
  - status: 200
    url: https://api.zayzoon.com/robots.txt
  - status: 200
    url: https://www.zayzoon.com/partners
  - status: 200
    url: https://info.zayzoon.com/partner-with-zayzoon
  - status: 0
    url: https://developers.zayzoon.com/
  reason: sales-gate
  state: gated
created: '2026-09-05'
description: ZayZoon is an Earned Wage Access (EWA) and financial-wellness provider, founded in 2014 with offices in Calgary, Alberta and Scottsdale, Arizona, that lets employees of participating businesses draw a portion of already-earned wages before payday. The product is distributed through payroll, PEO and HCM platforms — ZayZoon advertises 300+ payroll and HCM integrations and is listed on the ADP Marketplace, isolved Network, AllianceHCM, PrismHR, Paylocity and Execupay — and is free for employers, with employees paying a flat per-transfer processing fee or choosing a fee-free option (Boost gift cards, ZayZoon Visa prepaid card). ZayZoon operates a partner API used by payroll providers to exchange employee, hours-worked and deduction data, but it publishes no public developer portal, API reference or machine-readable specification; access is arranged through the partner program. NMLS ID 2635812.
image: https://www.zayzoon.com/hubfs/Featured_ZayZoon.png
layout: provider
modified: '2026-09-05'
name: ZayZoon
nav: Providers
network: true
overview: 'ZayZoon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Earned Wage Access, On-Demand Pay, Payroll, and Human Resources.


  ZayZoon''s developer surface includes pricing, signup flow, support, engineering blog, and 22 more developer resources.'
plans:
- name: ZayZoon Plans Pricing
  plan_count: 3
  slug: zayzoon-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: ZayZoon Rate Limits
  slug: zayzoon-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 19.5
      score: 28.5
      weight: 0.15
    base: 29.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.6
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 30.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZayZoon Domain Security
  slug: zayzoon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ZayZoon Vulnerability Disclosure
  slug: zayzoon-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ZayZoon Trust Center
  slug: zayzoon-trust-center
  summary_line: SOC 2 Type II
slug: zayzoon
tags:
- Company
- Earned Wage Access
- On-Demand Pay
- Payroll
- Human Resources
- Employee Benefits
- Financial Wellness
- Fintech
- Payments
- Embedded Finance
website: https://www.zayzoon.com/
---
