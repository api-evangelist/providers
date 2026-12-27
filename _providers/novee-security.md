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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://novee.security/blog/feed/
- group: auth
  href: https://artifacts.apis.io/novee-security/security/novee-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novee-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novee.security/
- group: other
  title: ''
  type: Product
  url: https://novee.security/product/
- group: company
  title: ''
  type: About
  url: https://novee.security/about/
- group: company
  title: ''
  type: Blog
  url: https://novee.security/blog/
- group: operate
  title: ''
  type: Support
  url: https://novee.security/contact/
- group: start
  title: ''
  type: SignUp
  url: https://novee.security/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novee.security/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novee.security/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/novee-security/terms/novee-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/novee-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/novee-security/privacy/novee-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/novee-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/novee-security/eligibility/novee-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/novee-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/novee-security/ai-preferences/novee-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/novee-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/novee-security/data-license/novee-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/novee-security-data-license.yml
created: '2026-07-17'
description: Novee Security (Novee) is a cybersecurity company delivering AI-driven penetration testing that finds vulnerabilities faster, validates defenses, and reduces cyber risk. Its autonomous offensive-security platform performs penetration testing at machine speed across web applications and APIs, and spans solutions including DAST, AI red teaming, manual penetration testing, bug bounty, and compliance testing. Backed by Canaan Partners, Novee is building continuous, AI-native security testing as an alternative to traditional DAST scanning and slow, periodic manual pentest cycles. The company publishes a marketing and product site, a vulnerability glossary, and a blog, but does not currently expose a public developer API, OpenAPI, SDKs, or documentation surface.
image: https://d2ooqtrark7773.cloudfront.net/wp-content/uploads/2026/01/novee.png
layout: provider
modified: '2026-10-06'
name: Novee Security
nav: Providers
network: true
overview: 'Novee Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Penetration Testing, and Artificial Intelligence.


  Novee Security''s developer surface includes engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/novee-security/novee-security-2026-08-07T185608.png
security:
- kind: domain-security
  name: Novee Security Domain Security
  slug: novee-security-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: novee-security
tags:
- Company
- Security
- Cybersecurity
- Penetration Testing
- Artificial Intelligence
- Application Security
- DAST
- Red Teaming
- Bug Bounty
- Compliance
- Vulnerability Management
website: https://novee.security/
---
