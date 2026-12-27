---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: API for Desktop Commander enabling AI-powered remote desktop control.
  name: Desktop Commander API
  slug: desktop-commander-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/desktopcommander-app/plans/desktopcommander-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/desktopcommander-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/desktopcommander-app/well-known/desktopcommander-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/desktopcommander-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/desktopcommander-app/hosts/desktopcommander-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/desktopcommander-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/desktopcommander-app/vendors/desktopcommander-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/desktopcommander-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.desktopcommander.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://desktopcommander.app/pricing/
- group: company
  title: ''
  type: Blog
  url: https://desktopcommander.app/blog/
- group: auth
  href: https://artifacts.apis.io/desktopcommander-app/security/desktopcommander-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desktopcommander-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://desktopcommander.app/
coverage:
  checked: '2026-11-05'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec discovered despite documentation pages.
  evidence:
  - status: 0
    url: https://api.desktopcommander.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Desktop Commander provides AI-powered remote control of your computer, allowing ChatGPT and Claude to read files, execute commands, and automate workflows directly on your machine. It emphasizes privacy by running on the user’s own device rather than a cloud sandbox, and offers integrations for popular AI assistants, supporting natural‑language interaction with the desktop environment.
image: https://desktopcommander.app/bg-social-share.png
layout: provider
modified: '2026-11-05'
name: Desktop Commander
nav: Providers
network: true
overview: 'Desktop Commander is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Desktop, Productivity, and ChatGPT.


  Desktop Commander''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Desktop Commander Plans Pricing
  plan_count: 2
  slug: desktopcommander-app-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 13.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Desktop Commander Domain Security
  slug: desktopcommander-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: desktopcommander-app
tags:
- Artificial Intelligence
- Automation
- Desktop
- Productivity
- ChatGPT
- Company
website: https://desktopcommander.app/
---
