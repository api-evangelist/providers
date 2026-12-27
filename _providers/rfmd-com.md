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
  href: https://artifacts.apis.io/rfmd-com/hosts/rfmd-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rfmd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rfmd-com/vendors/rfmd-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rfmd-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RFMD
- group: auth
  href: https://artifacts.apis.io/rfmd-com/security/rfmd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rfmd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rfmd.com
coverage:
  checked: '2026-12-23'
  detail: rfmd.com 301-redirects to www.qorvo.com, whose About timeline states 'TriQuint and RFMD announce an agreement to merge and operate under a new name as Qorvo'; RFMD has no surface of its own and its GitHub org (github.com/RFMD) holds only a 2012 fork of knockout-mvc, with no API contract.
  evidence:
  - status: 301
    url: https://rfmd.com
  - status: 200
    url: https://www.qorvo.com/about
  - status: 200
    url: https://api.github.com/orgs/rfmd
  reason: defunct
  state: none
created: '2026-12-23'
description: RFMD (RF Micro Devices) was a US designer and manufacturer of radio-frequency semiconductors - power amplifiers, RF front-end modules, GaN and GaAs components for mobile phones, wireless infrastructure and cable TV. RFMD and TriQuint agreed to merge and operate under the new name Qorvo, and rfmd.com now permanently redirects (HTTP 301) to qorvo.com. RFMD no longer trades under its own name and never published a public developer API; this record is kept as a defunct, absorbed brand.
layout: provider
modified: '2026-12-23'
name: RFMD
nav: Providers
network: true
overview: RFMD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, RF, Wireless, and Hardware.
random_paper: 29
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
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
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RFMD Domain Security
  slug: rfmd-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: rfmd-com
tags:
- Company
- Semiconductors
- RF
- Wireless
- Hardware
- Defunct
website: https://rfmd.com
---
