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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Carma provides an AI‑driven workspace for construction teams; API details are not publicly documented.
  name: Carma API
  slug: carma-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/joincarma-com/hosts/joincarma-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joincarma-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/joincarma-com/security/joincarma-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/joincarma-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/joincarma-com/security/joincarma-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joincarma-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joincarma.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joincarma.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joincarma.com/terms-of-use
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on any discovered host.
  evidence:
  - status: 404
    url: https://api.joincarma.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Carma provides an AI‑driven workspace that helps construction teams manage equipment, jobs, and profit margins. Their platform, featuring the virtual operator Adam, automates repair coordination, tracks idle time, and optimizes resource allocation across fleets. By analyzing data from machines and crews, Carma identifies profit leaks within 24 hours, offers cost‑effective repair recommendations, and improves overall operational efficiency for contractors and service providers.
image: https://framerusercontent.com/assets/7NO1TfluhHTw9m4Qgw6LzyzLo.jpg
layout: provider
modified: '2026-12-17'
name: Carma
nav: Providers
network: true
overview: Carma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Artificial Intelligence, and Fleet Management.
random_paper: 32
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Carma Domain Security
  slug: joincarma-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Carma Trust Center
  slug: joincarma-com-trust-center
  summary_line: trust center published
slug: joincarma-com
tags:
- Company
- Construction
- Artificial Intelligence
- Fleet Management
website: https://www.joincarma.com/
---
