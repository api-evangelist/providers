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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/reditus-space/hosts/reditus-space-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reditus-space-hosts.yml
- group: auth
  href: https://artifacts.apis.io/reditus-space/security/reditus-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reditus-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reditus.space/
- group: operate
  title: ''
  type: Contact
  url: https://www.reditus.space/contact
- group: company
  title: ''
  type: Careers
  url: https://www.reditus.space/careers
- group: company
  title: ''
  type: Newsroom
  url: https://www.reditus.space/news/ycannouncement
coverage:
  checked: '2026-12-23'
  detail: Reditus Space's Framer site (www.reditus.space) covers only its ENOS reusable reentry spacecraft, news, careers and a contact form; it has no docs or developer pages (/docs and /developers 404), no llms.txt, no GitHub org, and api.reditus.space does not resolve.
  evidence:
  - status: 200
    url: https://www.reditus.space/
  - status: 404
    url: https://www.reditus.space/docs
  - status: 404
    url: https://www.reditus.space/developers
  - status: 404
    url: https://www.reditus.space/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Reditus Space Inc. is a Y Combinator (Winter 2025) backed space company building ENOS, a reusable satellite and reentry vehicle that carries payloads to low Earth orbit and returns them to Earth, offering launch-provider-agnostic integration, autonomous in-orbit operations and controlled reentry for microgravity manufacturing, hypersonic reentry testing and spaceflight qualification. It publishes no public API, SDK or developer documentation; engagement is through direct contact with the team.
image: https://framerusercontent.com/assets/zs5fmOaWZvq2uZS15QoIrHxjBgo.jpg
layout: provider
modified: '2026-12-23'
name: Reditus Space
nav: Providers
network: true
overview: Reditus Space is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Satellite Operations, Reusable Satellites, Microgravity Manufacturing, High‑Hypersonic Testing, and Spaceflight Qualification.
random_paper: 17
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reditus Space Domain Security
  slug: reditus-space-domain-security
  summary_line: TLSv1.3 · HSTS
slug: reditus-space
tags:
- Satellite Operations
- Reusable Satellites
- Microgravity Manufacturing
- High‑Hypersonic Testing
- Spaceflight Qualification
- Launch Services
website: https://www.reditus.space/
---
