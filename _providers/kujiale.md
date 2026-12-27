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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kujiale/well-known/kujiale-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kujiale-well-known.yml
- group: other
  href: https://artifacts.apis.io/kujiale/hosts/kujiale-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kujiale-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kujiale.com/festatic/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kujiale.com/festatic/privacy_policy
- group: company
  title: ''
  type: Newsroom
  url: https://b.kujiale.com/news
- group: start
  title: ''
  type: Login
  url: https://www.kujiale.com/vc/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kujiale
- group: auth
  href: https://artifacts.apis.io/kujiale/security/kujiale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kujiale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kujiale.com/
- group: other
  href: https://artifacts.apis.io/kujiale/privacy/kujiale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kujiale-privacy-policy.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.kujiale.com/api/mcp
  - status: 200
    url: https://www.kujiale.com/
  reason: partner-login
  state: gated
created: '2026-10-22'
description: Kujiale (酷家乐) is a Chinese technology company offering a cloud‑based 3D design platform for home decoration, interior design, commercial spaces and AI‑generated visualizations. It provides an online suite where users can create, render and collaborate on virtual models, leveraging AI to generate designs from text or images, and supports e‑commerce, architecture and marketing workflows. The platform serves both consumers and enterprises, integrating cloud rendering, AI tools and a marketplace for design assets. backed by coatue) and added to the network as a stub for full-pipeline profiling.
image: https://qhstaticssl.kujiale.com/image/jpeg/1752568141788/D4E4E6708A6C1A228332D8FA187B0421.jpg
layout: provider
modified: '2026-10-22'
name: Kujiale
nav: Providers
network: true
overview: Kujiale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Design, Cloud Design, Artificial Intelligence, Interior Design, and Home Decoration.
random_paper: 21
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 9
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
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kujiale/kujiale-2026-11-03T134605.png
security:
- kind: domain-security
  name: Kujiale Domain Security
  slug: kujiale-domain-security
  summary_line: TLSv1.2
slug: kujiale
tags:
- 3D Design
- Cloud Design
- Artificial Intelligence
- Interior Design
- Home Decoration
website: https://www.kujiale.com/
---
