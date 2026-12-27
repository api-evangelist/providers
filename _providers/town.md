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
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.town.com/pricing
- group: commercial
  href: https://artifacts.apis.io/town/plans/town-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/town-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.town.com/updates
- group: company
  title: ''
  type: Website
  url: https://www.town.com
- group: start
  title: ''
  type: SignUp
  url: https://www.town.com/sign-up
- group: auth
  href: https://artifacts.apis.io/town/security/town-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/town-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/town/security/town-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/town-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/town/well-known/town-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/town-well-known.yml
- group: other
  href: https://artifacts.apis.io/town/well-known/town-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/town-robots.txt
- group: agent
  href: https://artifacts.apis.io/town/llms/town-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/town-llms.txt
- group: other
  href: https://artifacts.apis.io/town/compliance/town-compliance.yml
  title: ''
  type: Attestations
  url: compliance/town-compliance.yml
created: '2026-07-17'
description: 'Town is a personal AI assistant that works across email, calendar, Slack, docs, WhatsApp, and the web. Users connect their accounts and Town — through a personal agent called a "Townie" — learns how they work, then suggests and runs automated "routines" (meeting briefs, email drafting, follow-ups, scheduling) on their behalf. Founded by Jean-Denis Greze (former Plaid CTO) and Tony Vincent (former Google product/AI lead), Town raised a $55M Series A led by Andreessen Horowitz (June 2026) with Forerunner Ventures, First Round, Alt Capital, and Conviction participating. Town publishes no public developer program: the product is fully auth-gated, api.town.com is a Convex backend deployment rather than a public API, and its robots.txt carries explicit Content-Signal declarations restricting AI training on its content.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/town.png
layout: provider
modified: '2026-10-06'
name: Town
nav: Providers
network: true
overview: 'Town is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Personal Assistant, and Productivity.


  Town''s developer surface includes pricing, engineering blog, signup flow, and 8 more developer resources.'
plans:
- name: Town Plans Pricing
  plan_count: 8
  slug: town-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/town/town-2026-09-02T164005.png
security:
- kind: domain-security
  name: Town Domain Security
  slug: town-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Town Trust Center
  slug: town-trust-center
  summary_line: trust center published
slug: town
tags:
- Company
- Artificial Intelligence
- Agents
- Personal Assistant
- Productivity
- Email
- Calendar
- Automation
website: https://www.town.com
---
