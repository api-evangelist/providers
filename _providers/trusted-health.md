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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.trustedhealth.com
- group: company
  title: ''
  type: About
  url: https://www.trustedhealth.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.trustedhealth.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.trustedhealth.com/blog/rss.xml
- group: start
  title: ''
  type: SignUp
  url: https://app.trustedhealth.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.trustedhealth.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustedhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustedhealth.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.trustedhealth.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.trustedhealth.com/security
- group: auth
  href: https://artifacts.apis.io/trusted-health/well-known/trusted-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trusted-health-security.txt
- group: agent
  href: https://artifacts.apis.io/trusted-health/well-known/trusted-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trusted-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/trusted-health/security/trusted-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trusted-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trusted-health/security/trusted-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trusted-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trusted-health/security/trusted-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trusted-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/trusted-health/terms/trusted-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trusted-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trusted-health/privacy/trusted-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trusted-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trusted-health/compliance/trusted-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trusted-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/trusted-health/eligibility/trusted-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trusted-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trusted-health/ai-preferences/trusted-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trusted-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trusted-health/data-license/trusted-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trusted-health-data-license.yml
created: '2026-07-17'
description: Trusted Health is a career marketplace and workforce platform for travel nurses and allied health professionals across the United States. Clinicians build a single Trusted profile and get matched to travel and per-diem assignments, with transparent pay, licensure and compact-state guidance, and support through onboarding, credentialing, and placement. Its Works.AI product gives healthcare employers an AI-assisted staffing and workforce-management tool. Backed by Craft Ventures, Trusted Health operates a consumer web and mobile application (app.trustedhealth.com) rather than a public developer API; no OpenAPI, developer portal, or SDK surface is published. This profile captures the company's real security, trust, and compliance posture.
image: https://cdn.prod.website-files.com/6154ac78893abf1d1530f251/617038e1b8ef6426cf001435_Trusted_Symbol_Webclip_256x256.png
layout: provider
modified: '2026-07-21'
name: Trusted Health
nav: Providers
network: true
overview: 'Trusted Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Healthcare, Nursing, and Staffing.


  Trusted Health''s developer surface includes engineering blog, signup flow, and 19 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 17.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trusted-health/trusted-health-2026-09-02T164424.png
security:
- kind: domain-security
  name: Trusted Health Domain Security
  slug: trusted-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Trusted Health Vulnerability Disclosure
  slug: trusted-health-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Trusted Health Trust Center
  slug: trusted-health-trust-center
  summary_line: SOC 2, ISO 27001
slug: trusted-health
tags:
- Company
- Marketplace
- Healthcare
- Nursing
- Staffing
- Travel Nursing
- Allied Health
- Workforce
website: https://www.trustedhealth.com
---
