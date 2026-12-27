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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for immigration data provided by ImmigrationDB
  name: ImmigrationDB API
  slug: immigrationdb-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/immigrationdb-com/security/immigrationdb-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/immigrationdb-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/immigrationdb-com/llms/immigrationdb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immigrationdb-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/immigrationdb-com/well-known/immigrationdb-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/immigrationdb-com-security.txt
- group: agent
  href: https://artifacts.apis.io/immigrationdb-com/well-known/immigrationdb-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immigrationdb-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/immigrationdb-com/hosts/immigrationdb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immigrationdb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/immigrationdb-com/vendors/immigrationdb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immigrationdb-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://immigrationdb.com/about/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immigrationdb.com/about/privacy/
- group: auth
  href: https://artifacts.apis.io/immigrationdb-com/security/immigrationdb-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/immigrationdb-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/immigrationdb-com/security/immigrationdb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immigrationdb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immigrationdb.com/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known hosts.
  evidence:
  - status: 200
    url: https://immigrationdb.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: ImmigrationDB provides an independent, free, source‑backed migration reference covering countries, cities, visas, reports and research. Every data point is linked to its official national, regional or international source, with scope and verification dates, and is available via machine‑readable access. The platform aims to help individuals and AI agents navigate migration information reliably.
image: https://immigrationdb.com/og/home.png
layout: provider
modified: '2026-11-12'
name: ImmigrationDB
nav: Providers
network: true
overview: ImmigrationDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Migration, Data, Open Data, and Free.
random_paper: 26
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.3
      score: 20.7
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.36
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immigrationdb-com/immigrationdb-com-2026-12-08T220138.png
security:
- kind: domain-security
  name: ImmigrationDB Domain Security
  slug: immigrationdb-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ImmigrationDB Vulnerability Disclosure
  slug: immigrationdb-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: immigrationdb-com
tags:
- Migration
- Data
- Open Data
- Free
website: https://immigrationdb.com/
---
