---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Echelon Fitness connected equipment and platform
  name: Echelon Fitness API
  slug: echelon-fitness-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/echelon-fitness/plans/echelon-fitness-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/echelon-fitness-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/echelon-fitness/llms/echelon-fitness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echelon-fitness-llms.txt
- group: agent
  href: https://artifacts.apis.io/echelon-fitness/well-known/echelon-fitness-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echelon-fitness-well-known.yml
- group: other
  href: https://artifacts.apis.io/echelon-fitness/hosts/echelon-fitness-hosts.yml
  title: ''
  type: Hosts
  url: hosts/echelon-fitness-hosts.yml
- group: other
  href: https://artifacts.apis.io/echelon-fitness/vendors/echelon-fitness-vendors.yml
  title: ''
  type: Vendors
  url: vendors/echelon-fitness-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://echelonfit.com/pages/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.echelonfit.com/home/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://echelonfit.com/pages/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://echelonfit.com/pages/quickstart
- group: company
  title: ''
  type: Blog
  url: https://echelonfit.com/blogs/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.echelonfit.com/
- group: auth
  href: https://artifacts.apis.io/echelon-fitness/security/echelon-fitness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echelon-fitness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://echelonfit.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL schema, gRPC, or WSDL contract could be retrieved; only a developer portal page was found.
  evidence:
  - status: 200
    url: https://dev.echelonfit.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Echelon Fitness is a leading provider of connected home fitness equipment, offering a range of smart treadmills, bikes, and strength machines that integrate with interactive workout classes and performance tracking. Their platform delivers real‑time metrics, personalized training plans, and community features, enabling users to train at home with studio‑quality experiences. The company emphasizes high‑quality hardware, subscription‑based content, and seamless integration across devices and mobile apps.
image: https://echelonfit.com/cdn/shop/files/Echelon-Product-Line-Comp-V2_1200x.png?v=1695398022
layout: provider
modified: '2026-11-30'
name: Echelon Fitness
nav: Providers
network: true
overview: 'Echelon Fitness is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Connected Devices, Home Gym, Subscription, and Health.


  Echelon Fitness'' developer surface includes support, getting-started guide, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Echelon Fitness Plans Pricing
  plan_count: 3
  slug: echelon-fitness-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 20.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Echelon Fitness Domain Security
  slug: echelon-fitness-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: echelon-fitness
tags:
- Fitness
- Connected Devices
- Home Gym
- Subscription
- Health
website: https://echelonfit.com
---
