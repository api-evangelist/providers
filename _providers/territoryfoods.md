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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/territoryfoods/well-known/territoryfoods-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/territoryfoods-well-known.yml
- group: other
  href: https://artifacts.apis.io/territoryfoods/hosts/territoryfoods-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/territoryfoods-hosts.yml
- group: other
  href: https://artifacts.apis.io/territoryfoods/vendors/territoryfoods-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/territoryfoods-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.territoryfoods.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.territoryfoods.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.territoryfoods.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.territoryfoods.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.territoryfoods.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.territoryfoods.com/blog
- group: auth
  href: https://artifacts.apis.io/territoryfoods/security/territoryfoods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/territoryfoods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.territoryfoods.com
coverage:
  checked: '2026-12-23'
  detail: OpenAPI endpoint returned HTML page, no spec found.
  evidence:
  - status: 200
    url: https://www.territoryfoods.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Territory Foods provides healthy, ready‑to‑eat meals delivered across the United States. Founded in 2011 by a group of friends in Washington, D.C., the company partners with independent chefs to create nutritionally balanced menus that cater to various diets, including vegan, paleo, and gluten‑free options. Their meals emphasize fresh, locally sourced ingredients, and the service operates in 27 states, offering customizable weekly menus and a focus on convenience and wellness.
image: https://images.prismic.io/territoryfoods/b458d349-3fe6-4179-979a-8063ce5ea318_Banner-Plant-Based+copy.jpg
layout: provider
modified: '2026-12-23'
name: Territory Foods
nav: Providers
network: true
overview: 'Territory Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meal Delivery, Healthy Eating, Subscription Service, and United States.


  Territory Foods'' developer surface includes support, getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Territory Foods Domain Security
  slug: territoryfoods-domain-security
  summary_line: TLSv1.3 · DMARC
slug: territoryfoods
tags:
- Company
- Meal Delivery
- Healthy Eating
- Subscription Service
- United States
website: https://www.territoryfoods.com
---
