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
- group: auth
  href: https://artifacts.apis.io/oneconnect/security/oneconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ocft.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ocft.com/en/en_privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ocft.com.sg/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://ocft.com/en/en_about/en_contact/
created: '2026-07-17'
description: 'OneConnect Financial Technology (NYSE: OCFT; HKEX: 6638) is a technology-as-a-service platform for financial institutions, incorporated in 2015 as an associate of China''s Ping An Group to externalize its banking and insurance technology. Its cloud-native, microservices platform spans digital banking, digital insurance, and the Gamma platform (AI voice, computer vision, blockchain and big-data analytics), serving hundreds of banks and insurers across China and Southeast Asia with ready-to-integrate financial technology components exposed through Open APIs. OneConnect raised a US$650M Series A in 2018 from investors including the SoftBank Vision Fund and SBI Group. Its APIs are delivered as enterprise B2B integrations rather than a public self-serve developer portal.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oneconnect.png
layout: provider
modified: '2026-07-20'
name: OneConnect
nav: Providers
network: true
overview: 'OneConnect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, Banking, and Insurance.


  OneConnect''s developer surface includes support and 4 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 16.6
      score: 8.6
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.96
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oneconnect/oneconnect-2026-08-07T190323.png
security:
- kind: domain-security
  name: OneConnect Domain Security
  slug: oneconnect-domain-security
  summary_line: DMARC
slug: oneconnect
tags:
- Company
- Fintech
- Financial Services
- Banking
- Insurance
- Artificial Intelligence
- Blockchain
- Cloud
- Technology as a Service
website: https://ocft.com/en/
---
