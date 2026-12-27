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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sendatradie provides job management SaaS but does not expose a public machine‑readable API.
  name: Sendatradie API
  slug: sendatradie-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sendatradie/well-known/sendatradie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendatradie-well-known.yml
- group: other
  href: https://artifacts.apis.io/sendatradie/hosts/sendatradie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sendatradie-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sendatradie/security/sendatradie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendatradie-domain-security.yml
created: '2026-11-30'
description: Sendatradie provides all‑in‑one job management software for Australian tradies, enabling scheduling, dispatch, invoicing and faster payments. The platform offers features such as real‑time job tracking, team chat, automated review requests, inventory management and integrations with Xero and MYOB. It serves industries like HVAC, plumbing, electrical, appliance repair and more, helping over 1,000 tradies streamline operations and grow their businesses.
layout: provider
modified: '2026-11-30'
name: Sendatradie
nav: Providers
network: true
overview: Sendatradie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job Management, Field Service Management, Australian, and Tradies.
random_paper: 36
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sendatradie Domain Security
  slug: sendatradie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sendatradie
tags:
- Company
- Job Management
- Field Service Management
- Australian
- Tradies
- Software-as-a-Service
---
