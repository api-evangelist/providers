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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://qusecure.com/
- group: company
  title: ''
  type: Blog
  url: https://www.qusecure.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.qusecure.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qusecure.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qusecure.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/qusecure/security/qusecure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qusecure-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/qusecure/terms/qusecure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qusecure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qusecure/privacy/qusecure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qusecure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qusecure/eligibility/qusecure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qusecure-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qusecure/ai-preferences/qusecure-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qusecure-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qusecure/data-license/qusecure-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qusecure-data-license.yml
created: '2026-07-17'
description: QuSecure is a post-quantum cybersecurity company whose QuProtect R3 platform helps enterprises and government agencies discover, remediate, and report on cryptographic risk ahead of the quantum-computing threat. The platform pairs Recon (automated inventory of cryptographic assets), Resilience (crypto-agile remediation of encryption without code changes or downtime), and Reporting (Cryptographic Bill of Materials / CBOM for NIST, FIPS, CNSA 2.0, and GDPR compliance). QuSecure serves telecom, defense, finance, and critical-infrastructure customers including Fortune 500 companies and U.S. federal agencies. This profile currently exposes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qusecure.png
layout: provider
modified: '2026-07-20'
name: QuSecure
nav: Providers
network: true
overview: 'QuSecure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Post-Quantum Cryptography, Cybersecurity, Cryptography, and Crypto-Agility.


  QuSecure''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qusecure/qusecure-2026-09-02T152721.png
security:
- kind: domain-security
  name: QuSecure Domain Security
  slug: qusecure-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qusecure
tags:
- Company
- Post-Quantum Cryptography
- Cybersecurity
- Cryptography
- Crypto-Agility
- Compliance
- Encryption
website: https://qusecure.com/
---
