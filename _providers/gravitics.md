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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gravitics provides orbital carrier platforms; API details are not publicly documented.
  name: Gravitics API
  slug: gravitics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gravitics/llms/gravitics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gravitics-llms.txt
- group: agent
  href: https://artifacts.apis.io/gravitics/well-known/gravitics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gravitics-well-known.yml
- group: other
  href: https://artifacts.apis.io/gravitics/hosts/gravitics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gravitics-hosts.yml
- group: other
  href: https://artifacts.apis.io/gravitics/vendors/gravitics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gravitics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gravitics.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.gravitics.com/team
- group: auth
  href: https://artifacts.apis.io/gravitics/security/gravitics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravitics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gravitics.com/
created: '2026-12-02'
description: Gravitics designs and builds orbital carrier platforms for space superiority, emergency response, and missile defense. Their modular space stations provide on‑demand capability for military, civil and commercial missions, enabling rapid deployment of payloads and interceptors in low Earth orbit and beyond.
image: https://cdn.prod.website-files.com/628bdd2fbfc8a0c28e951c1f/66c8964758874ed06834db74_logo-white.svg
layout: provider
modified: '2026-12-02'
name: Gravitics
nav: Providers
network: true
overview: Gravitics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Defense, and Orbital.
random_paper: 12
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 5.0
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravitics/gravitics-2026-12-08T213143.png
security:
- kind: domain-security
  name: Gravitics Domain Security
  slug: gravitics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gravitics
tags:
- Company
- Space
- Aerospace
- Defense
- Orbital
website: https://www.gravitics.com/
---
