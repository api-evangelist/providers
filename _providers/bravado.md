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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bravado/security/bravado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bravado-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bravado.co/
coverage:
  checked: '2026-08-14'
  detail: bravado.co refuses HTTPS outright and serves a Gandi "this domain name is parked by the owner" page over plain HTTP for every path, so the War Room product, its GraphQL backend and any developer surface are simply gone from the public internet.
  evidence:
  - status: 0
    url: https://bravado.co/
  - status: 200
    url: http://bravado.co/
  - status: 200
    url: http://bravado.co/.well-known/agent-card.json
  - status: 200
    url: http://bravado.co/openapi.json
  - status: 0
    url: https://bravado.me/war-room
  reason: defunct
  state: none
created: '2026-07-17'
description: Bravado is a community platform for sales professionals, best known as the War Room, which it describes as the world's largest online sales community with more than 400,000 members. Founded in 2016 and headquartered in San Francisco, Bravado offers career networking, anonymous peer Q&A, a jobs and hiring marketplace that matches sales talent with companies, an AI recruiter called Hunter, and a virtual "commission points" rewards currency, delivered through the web and a mobile app. The company is backed by Redpoint Ventures. Bravado does not publish a public developer API; its product is built on an internal GraphQL backend. As of this profile's enrichment date the primary domain bravado.co resolves to a Gandi parking page ("this domain name is unavailable") and is not serving the live product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bravado.png
layout: provider
modified: '2026-08-14'
name: Bravado
nav: Providers
network: true
overview: Bravado is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Community, Sales Enablement, and Careers.
random_paper: 15
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bravado Domain Security
  slug: bravado-domain-security
  summary_line: no transport/DNS hardening detected
slug: bravado
tags:
- Company
- Sales
- Community
- Sales Enablement
- Careers
- Recruiting
- Jobs Marketplace
- Professional Network
website: https://bravado.co/
---
