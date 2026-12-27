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
api_count: 1
apis:
- description: Aurigraph - Decentralized Ledger Technology
  name: Aurigraph API
  slug: aurigraph-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.aurigraph.io/blog/
- group: other
  href: https://artifacts.apis.io/aurigraphdltcorporation/hosts/aurigraphdltcorporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aurigraphdltcorporation-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.aurigraph.io/
- group: auth
  href: https://artifacts.apis.io/aurigraphdltcorporation/security/aurigraphdltcorporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurigraphdltcorporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aurigraph.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aurigraph.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aurigraph.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.aurigraph.io/investors
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aurigraph.io/investors
- group: commercial
  href: https://artifacts.apis.io/aurigraphdltcorporation/terms/aurigraphdltcorporation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aurigraphdltcorporation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aurigraphdltcorporation/privacy/aurigraphdltcorporation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aurigraphdltcorporation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aurigraphdltcorporation/eligibility/aurigraphdltcorporation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aurigraphdltcorporation-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aurigraphdltcorporation/data-license/aurigraphdltcorporation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aurigraphdltcorporation-data-license.yml
coverage:
  checked: 2026-09-26
  detail: Docs pages return HTML shells with no machine‑readable spec despite HTTP 200
  evidence:
  - status: 200
    url: https://www.aurigraph.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Aurigraph DLT Corporation is a blockchain-focused company offering decentralized ledger technology solutions. It provides a platform for building, deploying, and managing distributed applications, with services ranging from tokenization to smart contract execution. The company emphasizes security, scalability, and regulatory compliance, targeting enterprises seeking to integrate DLT into their operations.
layout: provider
modified: '2026-10-06'
name: Aurigraphdltcorporation
nav: Providers
network: true
overview: 'Aurigraphdltcorporation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, DLT, Decentralized, Enterprise, and Platform.


  Aurigraphdltcorporation''s developer surface includes engineering blog, documentation, support, getting-started guide, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.93
  coverage:
    artifact_dirs: 13
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aurigraphdltcorporation/aurigraphdltcorporation-2026-10-11T100856.png
security:
- kind: domain-security
  name: Aurigraphdltcorporation Domain Security
  slug: aurigraphdltcorporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aurigraphdltcorporation
tags:
- Blockchain
- DLT
- Decentralized
- Enterprise
- Platform
- Company
website: https://www.aurigraph.io
---
