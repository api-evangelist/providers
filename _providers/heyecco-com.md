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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/heyecco-com/vendors/heyecco-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyecco-com-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/heyecco-com/plans/heyecco-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heyecco-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/heyecco-com/llms/heyecco-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyecco-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/heyecco-com/well-known/heyecco-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heyecco-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/heyecco-com/hosts/heyecco-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyecco-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.heyecco.com/sign-up
- group: auth
  href: https://artifacts.apis.io/heyecco-com/security/heyecco-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyecco-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyecco.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.heyecco.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://heyecco.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://heyecco.com/support
- group: company
  title: ''
  type: Blog
  url: https://heyecco.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://heyecco.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyecco.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyecco.com/privacy
coverage:
  checked: '2026-11-11'
  detail: OpenAPI spec at https://api.heyecco.com/openapi.json returns 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.heyecco.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-11'
description: Hey Ecco provides a collaborative AI‑agent board that helps small teams keep goals, decisions, and proof together. Founded by Saad Ahmed of Cosmic Labs, the platform lets agents and humans share tasks, capture outcomes, and maintain a persistent record of work across sessions. The service includes pricing plans, documentation, and support for integrating various AI models into a shared workspace.
image: https://heyecco.com/og/site.png
layout: provider
modified: '2026-11-11'
name: Hey Ecco
nav: Providers
network: true
overview: 'Hey Ecco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Productivity, Boards, and Software-as-a-Service.


  Hey Ecco''s developer surface includes signup flow, getting-started guide, support, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Hey Ecco Plans Pricing
  plan_count: 2
  slug: heyecco-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heyecco-com/heyecco-com-2026-12-08T214525.png
security:
- kind: domain-security
  name: Hey Ecco Domain Security
  slug: heyecco-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heyecco-com
tags:
- Collaboration
- Artificial Intelligence
- Productivity
- Boards
- Software-as-a-Service
- Company
website: https://heyecco.com/
---
