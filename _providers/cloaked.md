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
- group: auth
  href: https://artifacts.apis.io/cloaked/security/cloaked-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloaked-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cloaked/security/cloaked-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloaked-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloaked.com
- group: start
  title: ''
  type: SignUp
  url: https://www.cloaked.com/get-started
- group: start
  title: ''
  type: Login
  url: https://my.cloaked.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloaked.com/plans
- group: company
  title: ''
  type: Blog
  url: https://www.cloaked.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.cloaked.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloaked.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloaked.com/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cloaked.com/
- group: agent
  href: https://artifacts.apis.io/cloaked/llms/cloaked-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloaked-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloaked/terms/cloaked-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloaked-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloaked/privacy/cloaked-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloaked-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloaked/eligibility/cloaked-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloaked-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloaked/ai-preferences/cloaked-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloaked-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloaked/data-license/cloaked-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloaked-data-license.yml
created: '2026-07-17'
description: Cloaked is a consumer privacy and identity-protection platform that lets people create unlimited unique identities to shield their real personal data. Each identity bundles a masked email address, a virtual phone number, an auto-generated password, and virtual payment cards so users can sign up for services without handing over their real contact information. The platform adds a built-in password manager, AI-powered spam call screening (Call Guard), dark web and SSN monitoring, automated data-broker removal across 120+ sites, and up to $1M in identity theft insurance. Cloaked emphasizes a zero-knowledge architecture with end-to-end encryption and is SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27701, and PCI DSS compliant. Backed by General Catalyst, Cloaked ships consumer apps (iOS, Android, web, browser extension) and a Cloaked Enterprise offering for businesses; it is a consumer-facing product with no publicly documented developer API at this time.
image: https://www.cloaked.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Cloaked
nav: Providers
network: true
overview: 'Cloaked is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Identity, Security, and Data Removal.


  Cloaked''s developer surface includes signup flow, pricing, engineering blog, support, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.87
  coverage:
    artifact_dirs: 12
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
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloaked/cloaked-2026-07-25T205639.png
security:
- kind: domain-security
  name: Cloaked Domain Security
  slug: cloaked-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Cloaked Trust Center
  slug: cloaked-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 27701:2019, PCI DSS v4.0.1, CASA Tier 2
slug: cloaked
tags:
- Company
- Privacy
- Identity
- Security
- Data Removal
- Password Manager
- Consumer
- Masked Email
- Virtual Phone
- Identity Theft Protection
website: https://www.cloaked.com
---
