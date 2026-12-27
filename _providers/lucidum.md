---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://lucidum.io/'', ''status'': 302, ''note'': ''declared website redirects to https://www.cyderes.com/ — a different registrable domain (lucidum.io -> cyderes.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://lucidum.io/
- group: docs
  title: ''
  type: Documentation
  url: https://lucidum.io/docs/
- group: operate
  title: ''
  type: Support
  url: https://www.cyderes.com/company/contact-us
- group: agent
  href: https://artifacts.apis.io/lucidum/well-known/lucidum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lucidum-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lucidum/well-known/lucidum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lucidum-security.txt
- group: auth
  href: https://artifacts.apis.io/lucidum/security/lucidum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lucidum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lucidum/security/lucidum-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lucidum-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lucidum/security/lucidum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucidum-domain-security.yml
created: '2026-07-17'
description: Lucidum is a cyber asset and security data platform (CAASM) that ingests, correlates, and enriches data from more than 500 sources to give security and IT teams a unified inventory of assets, identities, data, and their relationships. The Security Data Fabric platform eliminates blind spots by connecting to existing SIEM, cloud, endpoint, and identity systems without extra ingestion charges, and surfaces unseen systems and accounts for exposure and attack-surface management. Lucidum was acquired by Cyderes and its capabilities are now delivered as part of the Cyderes "Meridian" platform. This profile originated as a GGV Capital portfolio lead and was enriched from Lucidum public web surface; the company publishes no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lucidum.png
layout: provider
modified: '2026-07-20'
name: Lucidum
nav: Providers
network: true
overview: 'Lucidum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, CAASM, Cyber Asset Management, and Attack Surface Management.


  Lucidum''s developer surface includes documentation, support, and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.93
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucidum/lucidum-2026-07-25T225638.png
security:
- kind: domain-security
  name: Lucidum Domain Security
  slug: lucidum-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lucidum Vulnerability Disclosure
  slug: lucidum-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lucidum
tags:
- Company
- Security
- CAASM
- Cyber Asset Management
- Attack Surface Management
- Security Data Fabric
- Asset Intelligence
website: https://lucidum.io/
---
