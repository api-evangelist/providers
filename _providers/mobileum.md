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
- group: company
  title: ''
  type: Website
  url: https://www.mobileum.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.mobileum.com/
- group: operate
  title: ''
  type: Support
  url: https://www.mobileum.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mobileum.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mobileum
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.mobileum.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.mobileum.com/trust-center
- group: auth
  href: https://artifacts.apis.io/mobileum/security/mobileum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobileum-domain-security.yml
- group: other
  href: https://artifacts.apis.io/mobileum/privacy/mobileum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mobileum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mobileum/compliance/mobileum-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mobileum-compliance.yml
created: '2026-07-17'
description: Mobileum is a telecom analytics and intelligence software vendor whose Active Intelligence Platform delivers AI-powered decisioning, risk management, and network insight for mobile network operators. Its product families span roaming management (traffic steering, GlobalRoamer, campaign management), risk management (revenue assurance and fraud detection via RAID), network security (cross-protocol signaling firewalls and SMS/voice protection), testing and service assurance (5G, eSIM, IoT, VoLTE testing, dsTest), customer experience, and data insights and monetization. Mobileum sells primarily to carriers as deployed/managed enterprise software and does not publish a public developer portal or open API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mobileum.png
layout: provider
modified: '2026-07-20'
name: Mobileum
nav: Providers
network: true
overview: 'Mobileum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Telecommunications, Roaming, and Fraud Prevention.


  Mobileum''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 20.4
      score: 10.0
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 4.8
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mobileum/mobileum-2026-08-07T183852.png
security:
- kind: domain-security
  name: Mobileum Domain Security
  slug: mobileum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mobileum Trust Center
  slug: mobileum-trust-center
  summary_line: ISO/IEC 27001:2022
slug: mobileum
tags:
- Company
- Enterprise
- Telecommunications
- Roaming
- Fraud Prevention
- Revenue Assurance
- Network Security
- Analytics
- Testing
website: https://www.mobileum.com/
---
