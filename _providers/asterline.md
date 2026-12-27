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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/asterline/hosts/asterline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asterline-hosts.yml
- group: other
  href: https://artifacts.apis.io/asterline/vendors/asterline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asterline-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AsterlineTrading
- group: auth
  href: https://artifacts.apis.io/asterline/security/asterline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asterline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asterlinetrading.com
coverage:
  checked: '2026-12-09'
  detail: Asterline is a prediction-market trading firm whose site lists only a home page and a careers form in its sitemap, with no docs host, OpenAPI, llms.txt or package, and an empty GitHub org (AsterlineTrading, 0 public repos).
  evidence:
  - status: 200
    url: https://asterlinetrading.com
  - status: 200
    url: https://asterlinetrading.com/sitemap.xml
  - status: 404
    url: https://asterlinetrading.com/openapi.json
  - status: 404
    url: https://asterlinetrading.com/docs
  - status: 200
    url: https://github.com/AsterlineTrading
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Asterline (asterlinetrading.com) is a Y Combinator-backed company building autonomous AI research infrastructure to discover empirical edge and validate it live on prediction markets, where it trades and where its own agents lead development of most of its strategies. Its public site carries a mission essay and a careers form; it publishes no developer program, API, SDK or documentation.
image: https://asterlinetrading.com/og-cover.png
layout: provider
modified: '2026-12-09'
name: Asterline
nav: Providers
network: true
overview: Asterline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Forecasting, Prediction Markets, AI Research, Autonomous Agents, and Trading Infrastructure.
plans:
- name: Asterline Plans Pricing
  plan_count: 0
  slug: asterline-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Asterline Rate Limits
  slug: asterline-rate-limits
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 8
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
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Asterline Domain Security
  slug: asterline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asterline
tags:
- Forecasting
- Prediction Markets
- AI Research
- Autonomous Agents
- Trading Infrastructure
- Artificial Intelligence
website: https://asterlinetrading.com
---
