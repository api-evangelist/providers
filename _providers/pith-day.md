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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/pith-day/plans/pith-day-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pith-day-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pith-day/llms/pith-day-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pith-day-llms.txt
- group: agent
  href: https://artifacts.apis.io/pith-day/well-known/pith-day-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pith-day-well-known.yml
- group: other
  href: https://artifacts.apis.io/pith-day/hosts/pith-day-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pith-day-hosts.yml
- group: other
  href: https://artifacts.apis.io/pith-day/vendors/pith-day-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pith-day-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://pith.day/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://pith.day/help/getting-started
- group: auth
  href: https://artifacts.apis.io/pith-day/security/pith-day-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pith-day-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pith.day/
- group: company
  title: ''
  type: Blog
  url: https://pith.day/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pith.day/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pith.day/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pith.day/privacy
- group: operate
  title: ''
  type: Help
  url: https://pith.day/help
coverage:
  checked: '2026-11-21'
  detail: Pith’s website provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://pith.day/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pith provides AI‑powered daily Instagram content creation for small businesses such as coffee carts, bakeries, nail salons, and boutique gyms. By learning a brand’s voice from its Instagram account, Pith drafts a story each morning that the owner can approve with a single tap, turning a ten‑minute task into a ninety‑second workflow. The service aims to relieve busy shop owners from the daily burden of social‑media posting, offering a simple, automated solution that integrates directly with Instagram. Founded to help owners who lack time for content creation, Pith combines AI assistants with a streamlined approval process, delivering consistent, brand‑aligned posts every day.
image: https://pith.day/opengraph-image?v=2026-11-17
layout: provider
modified: '2026-11-21'
name: Pith
nav: Providers
network: true
overview: 'Pith is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Social Media, Automation, and Small Business.


  Pith''s developer surface includes getting-started guide, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Pith Plans Pricing
  plan_count: 2
  slug: pith-day-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: derived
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
  name: Pith Domain Security
  slug: pith-day-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pith-day
tags:
- Company
- Artificial Intelligence
- Social Media
- Automation
- Small Business
- Instagram
website: https://pith.day/
---
