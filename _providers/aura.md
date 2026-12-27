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
  href: https://artifacts.apis.io/aura/security/aura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aura-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aura/security/aura-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aura-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.aura.com/security/security-standards
- group: company
  title: ''
  type: Website
  url: https://aura.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aura.com/pricing
- group: start
  title: ''
  type: Login
  url: https://my.aura.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://help.aura.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.aura.com/digital-security-101
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aura.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aura.com/legal
- group: other
  href: https://artifacts.apis.io/aura/privacy/aura-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aura-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aura/compliance/aura-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aura-compliance.yml
- group: other
  href: https://artifacts.apis.io/aura/eligibility/aura-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aura-eligibility.yml
created: '2026-07-17'
description: Aura is an all-in-one consumer digital-safety company that protects individuals and families from identity theft, financial fraud, scams, and online threats. Its subscription service bundles credit and identity monitoring with up to millions in identity-theft insurance, suspicious-transaction alerts, dark-web monitoring, a privacy assistant that removes personal data from data brokers, parental controls and safe-gaming alerts, an encrypted vault and password manager, spam-call protection, a VPN, and antivirus. Aura is a direct-to-consumer product with no public developer API; this profile captures its identity, security posture, and compliance surface. Backed by Accel, Cowboy Ventures, General Catalyst, and Partech.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aura.png
layout: provider
modified: '2026-07-18'
name: Aura
nav: Providers
network: true
overview: 'Aura is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Digital Safety, Identity Theft Protection, and Cybersecurity.


  Aura''s developer surface includes pricing, support, engineering blog, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 18.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aura/aura-2026-07-25T201731.png
security:
- kind: domain-security
  name: Aura Domain Security
  slug: aura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aura Trust Center
  slug: aura-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS
slug: aura
tags:
- Company
- Consumer
- Digital Safety
- Identity Theft Protection
- Cybersecurity
- Privacy
- Antivirus
- VPN
- Parental Controls
- Fraud Prevention
website: https://aura.com/
---
