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
- description: United States ham radio callsigns
  name: Callook.info
  slug: callookinfo
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/callook-info/hosts/callook-info-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/callook-info-hosts.yml
- group: auth
  href: https://artifacts.apis.io/callook-info/security/callook-info-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callook-info-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callook.info
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-19'
  detail: API reference page provides endpoints but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://callook.info/api_reference.php
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Callook.info provides a simple, no‑nonsense lookup service for United States amateur (ham) radio callsigns. Users can query a callsign to retrieve licensing information, operator details, and status as recorded by the FCC. The site offers both a human‑readable web interface and a machine‑readable JSON API, making it useful for hobbyists, developers, and radio enthusiasts building applications that need real‑time callsign validation or data enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/callook-info.png
layout: provider
modified: '2026-05-28'
name: Callook.info
nav: Providers
network: true
overview: Callook.info is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, Public APIs, Amateur Radio, and Callsign Lookup.
random_paper: 14
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.16
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callook-info/callook-info-2026-06-20T173845.png
security:
- kind: domain-security
  name: Callook.info Domain Security
  slug: callook-info-domain-security
  summary_line: TLSv1.3 · HSTS
slug: callook-info
tags:
- Open Data
- Public APIs
- Amateur Radio
- Callsign Lookup
website: https://callook.info
---
