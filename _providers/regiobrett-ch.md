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
- description: API for Regiobrett digital pinboard service
  name: Regiobrett API
  slug: regiobrett-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/regiobrett-ch/llms/regiobrett-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regiobrett-ch-llms.txt
- group: other
  href: https://artifacts.apis.io/regiobrett-ch/hosts/regiobrett-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regiobrett-ch-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regiobrett.ch/datenschutz
- group: auth
  href: https://artifacts.apis.io/regiobrett-ch/security/regiobrett-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regiobrett-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regiobrett.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://regiobrett.ch/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://regiobrett.ch/api/agent/v1/notices?limit=5
coverage:
  checked: '2026-11-23'
  detail: API reference requires authentication and no public contract is available.
  evidence:
  - status: 405
    url: https://regiobrett.ch/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-22'
description: Regiobrett is a regional digital pinboard service for the Ostschweiz (Eastern Switzerland). It allows users and businesses to post announcements, events, jobs, and services on a community board. The platform is operated by Witzelfitz Consulting GmbH, based in St. Gallen, and offers daily curated listings for various local categories, supporting both free and paid postings.
layout: provider
modified: '2026-11-22'
name: Witzelfitz Consulting GmbH
nav: Providers
network: true
overview: 'Witzelfitz Consulting GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Pinboard, Community, Switzerland, and Ostschweiz.


  Witzelfitz Consulting GmbH''s developer surface includes documentation, API reference, and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 11.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Witzelfitz Consulting GmbH Domain Security
  slug: regiobrett-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: regiobrett-ch
tags:
- Company
- Digital Pinboard
- Community
- Switzerland
- Ostschweiz
website: https://regiobrett.ch/
---
