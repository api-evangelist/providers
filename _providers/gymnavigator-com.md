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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/gymnavigator-com/security/gymnavigator-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gymnavigator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gymnavigator-com/well-known/gymnavigator-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gymnavigator-com-security.txt
- group: agent
  href: https://artifacts.apis.io/gymnavigator-com/well-known/gymnavigator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gymnavigator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gymnavigator-com/hosts/gymnavigator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gymnavigator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gymnavigator-com/vendors/gymnavigator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gymnavigator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gymnavigator.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gymnavigator.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://gymnavigator.com/workout-center/plans/
- group: company
  title: ''
  type: Blog
  url: https://gymnavigator.com/blog/
- group: auth
  href: https://artifacts.apis.io/gymnavigator-com/security/gymnavigator-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gymnavigator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gymnavigator-com/security/gymnavigator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gymnavigator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gymnavigator.com/
coverage:
  checked: '2026-11-10'
  detail: GraphQL endpoint https://coach.gymnavigator.com/graphql returns 429, indicating authentication required.
  evidence:
  - status: 429
    url: https://coach.gymnavigator.com/graphql
  reason: auth-required
  state: gated
created: '2026-11-10'
description: Gym Navigator is a worldwide gym directory helping users find gyms and fitness facilities with a single click. It indexes over 36,000 gyms across more than 2,200 cities in 162 countries, providing details such as distance, ratings, photos, opening hours, and exercise guides. Founded in 2019, the service aims to simplify gym discovery and support fitness enthusiasts in locating suitable locations globally.
image: https://gymnavigator.com/icon-64.png
layout: provider
modified: '2026-11-10'
name: Gym Navigator
nav: Providers
network: true
overview: 'Gym Navigator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Directory, Gyms, and Global.


  Gym Navigator''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Gym Navigator Plans Pricing
  plan_count: 0
  slug: gymnavigator-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 12.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gymnavigator-com/gymnavigator-com-2026-12-08T213645.png
security:
- kind: domain-security
  name: Gym Navigator Domain Security
  slug: gymnavigator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gym Navigator Vulnerability Disclosure
  slug: gymnavigator-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gymnavigator-com
tags:
- Fitness
- Directory
- Gyms
- Global
website: https://gymnavigator.com/
---
