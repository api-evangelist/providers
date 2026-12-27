---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Snug Planner provides a personal planning platform with calendar, to‑do, shopping list, recipe, and file integration, plus AI‑assisted planning via Claude or ChatGPT.
  name: Snug Planner API
  slug: snug-planner-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/snugplanner-com/plans/snugplanner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snugplanner-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/snugplanner-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/snugplanner-com/llms/snugplanner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snugplanner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/snugplanner-com/well-known/snugplanner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snugplanner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/snugplanner-com/hosts/snugplanner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snugplanner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snugplanner-com/vendors/snugplanner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snugplanner-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://snugplanner.com/docs/getting-started/
- group: auth
  href: https://artifacts.apis.io/snugplanner-com/security/snugplanner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snugplanner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snugplanner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://snugplanner.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://snugplanner.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://snugplanner.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://snugplanner.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snugplanner.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snugplanner.com/terms/
coverage:
  checked: '2026-11-25'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://snugplanner.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Snug Planner is a personal planning platform that consolidates calendars, to‑do lists, shopping lists, recipes, and files into one unified app. It syncs across devices, integrates with Google Calendar, Outlook, Todoist, Microsoft To Do, AnyList, Google Keep, Notion, and more, offering AI‑assisted planning via Claude or ChatGPT. The service provides a free tier for individuals and a paid Plus tier with expanded storage and sharing features, all without ads or tracking.
image: https://snugstudiomedia.snugplanner.com/2026/09/206bdb1f88444eab999d0ee71db1ef0d.png
layout: provider
modified: '2026-11-24'
name: Snug Planner
nav: Providers
network: true
overview: 'Snug Planner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Planner, Calendar, To-Do, Shopping list, and Notes.


  Snug Planner''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Snug Planner Plans Pricing
  plan_count: 2
  slug: snugplanner-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snug Planner Domain Security
  slug: snugplanner-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: snugplanner-com
tags:
- Planner
- Calendar
- To-Do
- Shopping list
- Notes
website: https://snugplanner.com/
---
