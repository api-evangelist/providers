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
api_count: 1
apis:
- description: Bidflow under construction page mentions an API for bid management but provides no documentation.
  name: Bidflow API
  slug: bidflow-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bidflow/hosts/bidflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bidflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/bidflow/vendors/bidflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bidflow-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.usebidflow.com/login
- group: auth
  href: https://artifacts.apis.io/bidflow/security/bidflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bidflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usebidflow.com
coverage:
  checked: '2026-12-10'
  detail: The provider website renders a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://usebidflow.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Bidflow is an early‑stage startup backed by Y Combinator that is currently rebuilding its platform. The public website https://usebidflow.com shows an under‑construction landing page stating the company is “building something new” and will share more soon. Contact is via team@usebidflow.com. The service appears to target advertising or marketing workflows, offering an API for bid management, though detailed product information is not yet published.
layout: provider
modified: '2026-12-10'
name: Bidflow
nav: Providers
network: true
overview: Bidflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Marketing, Bidding, Startups, and Y Combinator.
random_paper: 23
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 5.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bidflow Domain Security
  slug: bidflow-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bidflow
tags:
- Advertising
- Marketing
- Bidding
- Startups
- Y Combinator
website: https://usebidflow.com
---
