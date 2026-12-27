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
- group: commercial
  href: https://artifacts.apis.io/somatic/plans/somatic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/somatic-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/somatic/hosts/somatic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/somatic-hosts.yml
- group: other
  href: https://artifacts.apis.io/somatic/vendors/somatic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/somatic-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://getsomatic.com/
- group: auth
  href: https://artifacts.apis.io/somatic/security/somatic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/somatic-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://getsomatic.com/#pricing
- group: start
  title: ''
  type: Login
  url: https://app.getsomatic.com/signin
- group: company
  title: ''
  type: Newsroom
  url: https://getsomatic.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getsomatic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/somatic/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@getsomatic
coverage:
  checked: '2026-12-23'
  detail: Somatic sells a managed bathroom-cleaning robot service; getsomatic.com links no developer docs or API, app.getsomatic.com is only a customer sign-in portal, api.getsomatic.com does not resolve, and its GitHub org holds only forks of ROS robotics packages.
  evidence:
  - status: 200
    url: https://getsomatic.com/
  - status: 200
    url: https://app.getsomatic.com/signin
  - status: 200
    url: https://github.com/getsomatic
  - status: 404
    url: https://getsomatic.com/privacy
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Somatic (Somatic Holdings Inc) builds and operates autonomous bathroom cleaning robots for commercial facilities with high-traffic restrooms. Its Bathroom Cleaning Robot (BCR) navigates a building on its own and cleans toilets, urinals and floors, picks up trash, refills water and chemicals and recharges itself, with remote monitoring and real-time alerts. It is sold as a managed service at a flat monthly price by operating time. Somatic publishes no public developer API; app.getsomatic.com is a customer sign-in portal.
image: https://getsomatic.com/images/somatic_logo_orange.png
layout: provider
modified: '2026-12-23'
name: Somatic
nav: Providers
network: true
overview: 'Somatic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Commercial Robotics, Autonomous Robots, Cleaning, and Facilities Management.


  Somatic''s developer surface includes pricing, YouTube channel, and 9 more developer resources.'
plans:
- name: Somatic Plans Pricing
  plan_count: 3
  slug: somatic-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Somatic Domain Security
  slug: somatic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: somatic
tags:
- Robotics
- Commercial Robotics
- Autonomous Robots
- Cleaning
- Facilities Management
- Bathroom Cleaning
website: https://getsomatic.com/
---
