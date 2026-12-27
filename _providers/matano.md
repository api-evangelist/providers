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
- description: Matano provides a cloud‑native SIEM platform with APIs for security telemetry ingestion and analytics.
  name: Matano API
  slug: matano-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/matano/hosts/matano-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/matano-hosts.yml
- group: other
  href: https://artifacts.apis.io/matano/vendors/matano-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/matano-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.matanosecurity.com/
- group: auth
  href: https://artifacts.apis.io/matano/security/matano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.matano.dev
coverage:
  checked: '2026-12-21'
  detail: Docs at https://docs.matanosecurity.com are reachable but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 307
    url: https://docs.matanosecurity.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Matano provides a cloud‑native SIEM built on a security data lake, enabling organizations to ingest petabyte‑scale security telemetry, perform real‑time analytics, and automate incident response across multi‑cloud environments. The platform offers solutions for security data lake, SIEM augmentation, endpoint security, identity security (ITDR), network detection and response, and API security, helping modernize SOC operations.
image: https://matanosecurity.com/api/og
layout: provider
modified: '2026-12-21'
name: Matano
nav: Providers
network: true
overview: 'Matano is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, SIEM, Cloud, Data Lake, and Open Source.


  Matano''s developer surface includes documentation and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: unknown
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
  name: Matano Domain Security
  slug: matano-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: matano
tags:
- Security
- SIEM
- Cloud
- Data Lake
- Open Source
website: https://www.matano.dev
---
