---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  href: https://artifacts.apis.io/imzala-net/hosts/imzala-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imzala-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/imzala-net/security/imzala-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imzala-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imzala.net/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://imzala.net/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: imzala.net provides a suite of specialized portals for mediators, lawyers, accountants, and trademark‑patent representatives in Turkey. The main site offers four distinct portals – arabulucu.imzala.net for mediation documents, hukuk.imzala.net for legal research and drafting, musavir.imzala.net for tax consultancy, and marka.imzala.net for trademark and patent bulletins. Each portal includes e‑signature invitations, case management tools, legal databases, tax calendars, and official gazette updates, serving professionals with free access and no registration required.
layout: provider
modified: '2026-11-12'
name: imzala.net
nav: Providers
network: true
overview: imzala.net is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Mediation, Tax, Trademarks, and Portal.
random_paper: 10
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imzala-net/imzala-net-2026-12-08T220233.png
security:
- kind: domain-security
  name: imzala.net Domain Security
  slug: imzala-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imzala-net
tags:
- Legal Tech
- Mediation
- Tax
- Trademarks
- Portal
website: https://imzala.net/
---
