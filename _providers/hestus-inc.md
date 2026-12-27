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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Hestus AI‑powered CAD autocomplete service
  name: Hestus API
  slug: hestus-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hestus-inc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/hestus-inc/changelog/hestus-inc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hestus-inc-changelog.yml
- group: other
  href: https://artifacts.apis.io/hestus-inc/hosts/hestus-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hestus-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/hestus-inc/vendors/hestus-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hestus-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hestus.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hestus.co/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.hestus.co/media
- group: other
  title: ''
  type: Leadership
  url: https://www.hestus.co/team
- group: company
  title: ''
  type: Blog
  url: https://www.hestus.co/blog
- group: auth
  href: https://artifacts.apis.io/hestus-inc/security/hestus-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hestus-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hestus.co
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on the API host or docs site.
  evidence:
  - status: unreachable
    url: https://api.hestus.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Hestus, Inc. provides AI‑powered autocomplete for computer‑aided design (CAD) tools, integrating directly into Autodesk Fusion 360, SolidWorks and other platforms. By analyzing sketches in real time, Hestus suggests construction lines, mirror operations and symmetry constraints, accelerating design workflows by up to 2.5× and reducing manual clicks. The service is offered as a cloud‑based plugin, requiring no extra software installation, and is used by thousands of engineers worldwide.
image: https://www.hestus.co/assets/shared/og-card.png
layout: provider
modified: '2026-12-17'
name: Hestus, Inc.
nav: Providers
network: true
overview: 'Hestus, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CAD, Artificial Intelligence, Autocomplete, Design, and Engineering.


  Hestus, Inc.''s developer surface includes changelog, engineering blog, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 15.1
      score: 8.2
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 12.0
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hestus, Inc. Domain Security
  slug: hestus-inc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hestus-inc
tags:
- CAD
- Artificial Intelligence
- Autocomplete
- Design
- Engineering
- Company
website: https://www.hestus.co
---
