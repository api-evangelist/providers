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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint for InSphero services
  name: InSphero GraphQL API
  slug: insphero-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/insphero/llms/insphero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insphero-llms.txt
- group: agent
  href: https://artifacts.apis.io/insphero/well-known/insphero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insphero-well-known.yml
- group: other
  href: https://artifacts.apis.io/insphero/hosts/insphero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insphero-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insphero.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insphero.com/privacy-policy-2/
- group: company
  title: ''
  type: Newsroom
  url: https://insphero.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://insphero.com/leadership/
- group: company
  title: ''
  type: Blog
  url: https://insphero.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InSphero
- group: auth
  href: https://artifacts.apis.io/insphero/security/insphero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insphero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insphero.com/
created: '2026-12-04'
description: InSphero provides 3D in‑vitro cell culture models, organ‑on‑chip platforms and related technologies to enable non‑animal drug testing. Their product portfolio includes spheroid and organoid models, microplate technologies, high‑content imaging, RNA‑sequencing and the RealBrain™ organ‑on‑chip system. They serve pharmaceutical, biotech and academic researchers seeking scalable, reproducible and human‑relevant data for safety and efficacy studies.
layout: provider
modified: '2026-12-04'
name: InSphero
nav: Providers
network: true
overview: 'InSphero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, In Vitro Models, and Organ-on-Chip.


  InSphero''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insphero/insphero-2026-12-08T220746.png
security:
- kind: domain-security
  name: InSphero Domain Security
  slug: insphero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: insphero
tags:
- Company
- Biotechnology
- Drug Discovery
- In Vitro Models
- Organ-on-Chip
website: https://insphero.com/
---
