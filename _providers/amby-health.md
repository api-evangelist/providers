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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/amby-health/hosts/amby-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amby-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/amby-health/integrations/amby-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amby-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amby-health/vendors/amby-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amby-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/amby-health/security/amby-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amby-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryamby.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tryamby.com/blog
- group: other
  title: ''
  type: Leadership
  url: https://www.tryamby.com/team
- group: operate
  title: ''
  type: Support
  url: https://www.tryamby.com/support
- group: start
  title: ''
  type: SignUp
  url: https://app.tryamby.com/get-started/invite?view=request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryamby.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryamby.com/privacy
- group: commercial
  title: Consumer Health Data Privacy Notice
  type: PrivacyPolicy
  url: https://www.tryamby.com/consumer-health-data
created: '2026-12-09'
description: Amby Health Inc. builds Amby ("short for ambitious"), a proactive AI health and fitness coach that works over text message. Amby reads training data from wearables and fitness apps such as Strava, Garmin and Apple Health, builds workouts and syncs them to your watch, sends proactive check-ins like a morning briefing, analyses activities afterwards, and accepts texts, photos and voice memos, always asking before changing a plan. Access is currently by invite. Backed by Y Combinator. No public developer API, documentation portal or developer program is published on tryamby.com.
image: https://www.tryamby.com/opengraph-image.jpg
layout: provider
modified: '2026-12-09'
name: Amby Health
nav: Providers
network: true
overview: 'Amby Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Fitness, Artificial Intelligence, and Coaching.


  Amby Health''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
plans:
- name: Amby Health Plans Pricing
  plan_count: 0
  slug: amby-health-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 12.1
      score: 7.7
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Amby Health Domain Security
  slug: amby-health-domain-security
  summary_line: TLSv1.3 · HSTS
slug: amby-health
tags:
- Company
- Health
- Fitness
- Artificial Intelligence
- Coaching
- Wearables
- Consumer Health
- Y Combinator
website: https://www.tryamby.com/
---
