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
  href: https://artifacts.apis.io/bezel/hosts/bezel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bezel-hosts.yml
- group: other
  href: https://artifacts.apis.io/bezel/vendors/bezel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bezel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bezel/security/bezel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bezel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trybezel.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.trybezel.com/
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Bezel is an AI transformation partner focused on private equity platforms, helping portfolio companies implement high‑return AI solutions across workflow automation, pricing, sales, and management reporting. Backed by Y‑Combinator, Bezel offers end‑to‑end services from AI audit to production deployment, aiming to accelerate revenue, expand margins, and improve decision velocity for its clients.
layout: provider
modified: '2026-12-10'
name: Bezel
nav: Providers
network: true
overview: Bezel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Private Equity, Transformation, Portfolio Management, and Y Combinator.
random_paper: 10
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.66
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bezel Domain Security
  slug: bezel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bezel
tags:
- Artificial Intelligence
- Private Equity
- Transformation
- Portfolio Management
- Y Combinator
- Company
website: https://www.trybezel.com/
---
