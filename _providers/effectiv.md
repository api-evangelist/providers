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
  url: https://effectiv.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.effectiv.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.effectiv.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/effectivai
- group: build
  href: https://artifacts.apis.io/effectiv/packages/effectiv-packages.yml
  title: ''
  type: Packages
  url: packages/effectiv-packages.yml
- group: build
  href: https://artifacts.apis.io/effectiv/packages/effectiv-packages.yml
  title: ''
  type: SDKs
  url: packages/effectiv-packages.yml
- group: auth
  href: https://artifacts.apis.io/effectiv/security/effectiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/effectiv-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/effectiv/llms/effectiv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/effectiv-llms.txt
created: '2026-07-17'
description: Effectiv is a real-time fraud and risk decisioning platform for banks and fintechs, founded in 2021 and acquired by Socure in 2024 for approximately $136M. Its AI-driven decisioning engine and orchestration layer let risk teams automate decisions across the customer lifecycle, integrating 50+ third-party data and solution providers behind one developer-friendly API. The platform spans identity verification (KYC and Know-Your-Business KYB), payment and identity fraud controls across card, ACH, wire, check, and real-time payment rails, AML transaction monitoring, and credit underwriting, backed by a unified case-management workspace and client-side Device Intelligence SDKs for iOS and React Native.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/effectiv.png
layout: provider
modified: '2026-07-19'
name: Effectiv
nav: Providers
network: true
overview: 'Effectiv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Fraud Prevention, Risk Management, and Decisioning.


  Effectiv''s developer surface includes documentation and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/effectiv/effectiv-2026-07-25T212936.png
security:
- kind: domain-security
  name: Effectiv Domain Security
  slug: effectiv-domain-security
  summary_line: DNSSEC · DMARC
slug: effectiv
tags:
- Company
- Security
- Fraud Prevention
- Risk Management
- Decisioning
- Identity Verification
- KYC
- KYB
- AML
- Transaction Monitoring
- Fintech
- Device Intelligence
website: https://effectiv.ai/
---
