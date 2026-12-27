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
- group: auth
  href: https://artifacts.apis.io/standard-intelligence/security/standard-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standard-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://si.inc
- group: company
  title: ''
  type: Blog
  url: https://si.inc/posts/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Standard-Intelligence
created: '2026-07-17'
description: Standard Intelligence (si.inc) is an aligned AGI research lab based in San Francisco building AI models that explore and learn like humans do. Its work includes hertz-dev, an open-source 8.5B-parameter autoregressive base model for interactive, full-duplex conversational audio; a fully general computer-action model that navigates websites, executes CAD sequences, and drives autonomously at 30 FPS; and The Heap, a 30-petabyte data-storage system built in San Francisco for under $500,000. The company has raised $75M from Sequoia and Spark Capital. It publishes research posts and open-source code on GitHub but does not currently expose a public developer API.
image: https://si.inc/icon.png
layout: provider
modified: '2026-07-21'
name: Standard Intelligence
nav: Providers
network: true
overview: 'Standard Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AGI, Machine Learning, and Foundation Models.


  Standard Intelligence''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.91
  coverage:
    artifact_dirs: 6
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/standard-intelligence/standard-intelligence-2026-09-02T160742.png
security:
- kind: domain-security
  name: Standard Intelligence Domain Security
  slug: standard-intelligence-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: standard-intelligence
tags:
- Company
- Artificial Intelligence
- AGI
- Machine Learning
- Foundation Models
- Speech AI
- Research
- Open Source
website: https://si.inc
---
