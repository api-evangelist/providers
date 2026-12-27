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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/getdialer-app/plans/getdialer-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getdialer-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getdialer-app/well-known/getdialer-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getdialer-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/getdialer-app/hosts/getdialer-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getdialer-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/getdialer-app/vendors/getdialer-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getdialer-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://getdialer.app/pricing
- group: start
  title: ''
  type: Login
  url: https://getdialer.app/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://getdialer.app/get-started
- group: auth
  href: https://artifacts.apis.io/getdialer-app/security/getdialer-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getdialer-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getdialer.app/
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation site renders content via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://getdialer.app/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Dialer is a platform that connects large language models like Claude and ChatGPT directly to a phone number, enabling AI agents to make outbound calls for research and outreach. It offers AI integration, real phone number calling, and a user-friendly interface with pricing plans for developers and enterprises. The service provides a way to automate voice interactions, leveraging AI to conduct professional calls, with features such as call logging, analytics, and customizable workflows.
image: https://dialer-qw8wbktvc-jaw9cs-projects.vercel.app/opengraph-image.png?2e0bc232e210f89d
layout: provider
modified: '2026-11-09'
name: Dialer
nav: Providers
network: true
overview: 'Dialer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Voice, Calls, Integration, and Platform.


  Dialer''s developer surface includes pricing, getting-started guide, and 7 more developer resources.'
plans:
- name: Dialer Plans Pricing
  plan_count: 3
  slug: getdialer-app-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/getdialer-app/getdialer-app-2026-12-08T212033.png
security:
- kind: domain-security
  name: Dialer Domain Security
  slug: getdialer-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getdialer-app
tags:
- Artificial Intelligence
- Voice
- Calls
- Integration
- Platform
website: https://getdialer.app/
---
