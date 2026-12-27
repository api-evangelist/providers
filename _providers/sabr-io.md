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
- group: other
  href: https://artifacts.apis.io/sabr-io/hosts/sabr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sabr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sabr-io/vendors/sabr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sabr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sabr-io/security/sabr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sabr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sabr.io
coverage:
  checked: '2026-12-23'
  detail: sabr.io, the only domain on record, has served a 'Coming Soon' holding page since 2020 (Wayback) and now serves an unrelated Central Arkansas rental-records placeholder, with no API, docs host, llms.txt or contract anywhere on it.
  evidence:
  - status: 200
    url: https://sabr.io/
  - status: 404
    url: https://sabr.io/sitemap.xml
  - status: 200
    url: https://web.archive.org/web/20200204020029/http://sabr.io/
  - status: 200
    url: https://web.archive.org/web/20160109220151/http://sabr.io/
  reason: defunct
  state: none
created: '2026-12-23'
description: EXA is listed in the 500 Global portfolio at the domain sabr.io. Archived snapshots of sabr.io from 2015-2016 show SABR.io, a company that monitored multiple blockchains to identify and locate criminal activity; by 2020 the domain served only a 'Coming Soon' holding page, and as of 2026-12-23 it serves an unrelated 'Central Arkansas rental house records, coming soon' page from a licensed Arkansas real estate broker. No API, developer documentation or machine-readable contract was found for EXA or SABR.io; the company appears to be defunct.
layout: provider
modified: '2026-12-23'
name: EXA
nav: Providers
network: true
overview: EXA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Defunct, and Fraud Prevention.
random_paper: 5
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EXA Domain Security
  slug: sabr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sabr-io
tags:
- Company
- Blockchain
- Defunct
- Fraud Prevention
website: https://sabr.io
---
