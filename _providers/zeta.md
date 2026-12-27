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
  href: https://artifacts.apis.io/zeta/security/zeta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zeta.tech/us/
- group: company
  title: ''
  type: Blog
  url: https://www.zeta.tech/us/resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.zeta.tech/us/company/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zeta.tech/us/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.zeta.tech/us/resources/trust-center/
- group: auth
  title: ''
  type: Compliance
  url: https://www.zeta.tech/us/resources/trust-center/
- group: other
  href: https://artifacts.apis.io/zeta/privacy/zeta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zeta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zeta/compliance/zeta-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zeta-compliance.yml
created: '2026-07-17'
description: Zeta is a next-generation banking and payment card processing platform for banks and financial institutions, offering a cloud-native omnistack to launch and manage credit, debit, prepaid, BNPL, and fleet card programs alongside loans and deposits. Its product suite spans Tachyon (core processing and real-time APIs and events), Neutrino (digital app experiences), Elena (conversational AI), Saturn (servicing and back-office operations), Luminos (engagement and rewards), and Zeus (data and analytics). Founded by Bhavin Turakhia and Ramki Gaddipati and backed by SoftBank Vision Fund, Zeta processes 25+ million cards across seven countries for institutions including HDFC Bank, Pluxee, and Sparrow. Zeta's platform is delivered to enterprise banking partners; its APIs are partner-gated rather than published on a public developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zeta.png
layout: provider
modified: '2026-07-21'
name: Zeta
nav: Providers
network: true
overview: 'Zeta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Card Processing, and Banking.


  Zeta''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 19.5
      score: 11.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeta/zeta-2026-09-02T171702.png
security:
- kind: domain-security
  name: Zeta Domain Security
  slug: zeta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zeta Trust Center
  slug: zeta-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, SOC 3, ISO/IEC 27001:2022, ISO/IEC 27701:2019, ISO 22301:2019, PCI DSS 4.0.1, PCI 3DS 1.0
slug: zeta
tags:
- Company
- Fintech
- Payments
- Card Processing
- Banking
- Cards
- Card Issuing
- Financial Services
website: https://www.zeta.tech/us/
---
