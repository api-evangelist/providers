---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RecApp provides an AI‑powered screen recording API as described on the website. No public machine‑readable contract was found.
  name: RecApp API
  slug: recapp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/recapp-dev/plans/recapp-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recapp-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/recapp-dev/well-known/recapp-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recapp-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/recapp-dev/hosts/recapp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recapp-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/recapp-dev/vendors/recapp-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recapp-dev-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://recapp.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recapp.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://recapp.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://recapp.dev/login
- group: company
  title: ''
  type: Blog
  url: https://recapp.dev/blog
- group: auth
  href: https://artifacts.apis.io/recapp-dev/security/recapp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recapp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recapp.dev/
coverage:
  checked: '2026-11-22'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL contracts were discovered despite probing known hosts.
  evidence:
  - status: 404
    url: https://api.recapp.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RecApp provides an AI‑powered screen recording platform that lets engineering teams capture demos, bug reports, product walkthroughs and collaborative videos directly from the browser. Users can record, share to Slack, and get automatic transcripts, AI‑generated summaries and voice‑overs. The service offers a free tier with 30 credits per month and pay‑as‑you‑go pricing at $0.02 per credit, with no per‑seat fees. It targets developers building together, offering integrations via an MCP server and a Chrome extension.
image: https://recapp.dev/brand-card.png
layout: provider
modified: '2026-11-22'
name: RecApp
nav: Providers
network: true
overview: 'RecApp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Screen Recording, Developer Tools, Collaboration, and Video.


  RecApp''s developer surface includes support, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: RecApp Plans Pricing
  plan_count: 1
  slug: recapp-dev-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RecApp Domain Security
  slug: recapp-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: recapp-dev
tags:
- Artificial Intelligence
- Screen Recording
- Developer Tools
- Collaboration
- Video
website: https://recapp.dev/
---
