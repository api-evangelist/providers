---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/deploy-robotics/plans/deploy-robotics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deploy-robotics-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/deploy-robotics/hosts/deploy-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deploy-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/deploy-robotics/vendors/deploy-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deploy-robotics-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://deployrobotics.co/docs/Deploy-OnePager.pdf
- group: auth
  href: https://artifacts.apis.io/deploy-robotics/security/deploy-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deploy-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deployrobotics.co/
- group: company
  title: ''
  type: Blog
  url: https://deployrobotics.co/blog/
- group: other
  title: ''
  type: RSSFeed
  url: https://deployrobotics.co/blog/feed.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deployrobotics/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/deployrobo
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/deploy
created: '2026-12-15'
description: Deploy Robotics is a San Francisco robotics company (Y Combinator F26) that puts AI-powered robots on hard-to-automate warehouse stations such as returns processing, kitting, autobagging and Amazon FBA prep. It staffs those stations around the clock with robots paired with remote human operators, guarantees throughput against customer SLAs from day one with no capital expenditure, and publishes an engineering blog on its robot hardware, CAN bus control and failure-detection models such as RoboJudge. No public developer API, documentation portal or developer program was found on its site.
image: https://media.licdn.com/dms/image/v2/D560BAQFSIlTdods8Ng/company-logo_200_200/B56aFfdsx5G0AE-/0/1792602983778/deployrobotics_logo?e=2147483647&v=beta&t=H6RaudFBawLYDWBqd8zmXfXivYPRH6AvDm1lyVEHRL0
layout: provider
modified: '2026-12-15'
name: Deploy Robotics
nav: Providers
network: true
overview: 'Deploy Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse Automation, Logistics, and Fulfillment.


  Deploy Robotics'' developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Deploy Robotics Plans Pricing
  plan_count: 1
  slug: deploy-robotics-plans-pricing
random_paper: 7
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deploy Robotics Domain Security
  slug: deploy-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deploy-robotics
tags:
- Company
- Robotics
- Warehouse Automation
- Logistics
- Fulfillment
- Artificial Intelligence
- Y Combinator
website: https://deployrobotics.co/
---
