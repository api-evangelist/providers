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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/openlp/hosts/openlp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openlp-hosts.yml
- group: build
  href: https://artifacts.apis.io/openlp/packages/openlp-packages.yml
  title: ''
  type: SDKs
  url: packages/openlp-packages.yml
- group: build
  href: https://artifacts.apis.io/openlp/packages/openlp-packages.yml
  title: ''
  type: Packages
  url: packages/openlp-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openlp.org/
- group: auth
  href: https://artifacts.apis.io/openlp/security/openlp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openlp.org/
- group: docs
  title: ''
  type: Documentation
  url: https://manual.openlp.org/
- group: company
  title: ''
  type: Blog
  url: https://openlp.org/blog/
- group: operate
  title: ''
  type: Support
  url: https://discuss.openlp.org/
- group: other
  title: ''
  type: Repository
  url: https://gitlab.com/openlp/openlp
coverage:
  checked: '2026-11-16'
  detail: OpenLP provides worship presentation software but offers no public developer program or API.
  evidence:
  - status: 200
    url: https://openlp.org/
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: OpenLP is a free, open‑source worship presentation software designed for churches and other worship settings. It provides tools for managing song lyrics, Bible verses, media, and slide presentations, supporting multiple screens and remote control. The project is community‑driven, with regular releases, documentation, forums, and a blog to help users set up and customize their worship experience.
layout: provider
modified: '2026-11-15'
name: OpenLP
nav: Providers
network: true
overview: 'OpenLP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Worship, Presentation, and Software.


  OpenLP''s developer surface includes documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.66
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 23.3
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: OpenLP Domain Security
  slug: openlp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openlp
tags:
- Company
- Open Source
- Worship
- Presentation
- Software
website: https://openlp.org/
---
