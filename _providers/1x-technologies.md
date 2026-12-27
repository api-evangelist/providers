---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/1x-technologies/plans/1x-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1x-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/1x-technologies/rate-limits/1x-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1x-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1x-technologies/finops/1x-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/1x-technologies-finops.yml
- group: auth
  href: https://artifacts.apis.io/1x-technologies/security/1x-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1x-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.1x.tech
- group: other
  title: ''
  type: Product
  url: https://www.1x.tech/neo
- group: other
  title: ''
  type: AI
  url: https://www.1x.tech/ai
- group: other
  title: ''
  type: Factory
  url: https://www.1x.tech/factory
- group: other
  title: ''
  type: Discover
  url: https://www.1x.tech/discover
- group: company
  title: ''
  type: Careers
  url: https://www.1x.tech/careers
- group: other
  title: ''
  type: Company
  url: https://www.1x.tech/company
- group: operate
  title: ''
  type: Contact
  url: https://www.1x.tech/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/1x-technologies
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/1x-technologies
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/1x_tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/1x-tech
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@1x-tech
- group: company
  title: ''
  type: Blog
  url: https://www.1x.tech/discover
- group: other
  title: ''
  type: ProductPage
  url: https://github.com/1x-technologies/1xgpt
created: '2026-05-23'
description: 1X Technologies is a humanoid robotics company headquartered in Palo Alto, California with vertically integrated manufacturing at the NEO Factory in Hayward. Its product line includes EVE (an earlier wheeled-base humanoid used for commercial pilots) and NEO, the company's bipedal consumer humanoid marketed as the "world's first consumer-ready humanoid robot for the home," with NEO Beta and NEO Gamma development variants and a consumer pre-order program. 1X is an OpenAI portfolio company and collaborates with NVIDIA on training-data generation and on-board model execution. The company maintains a public GitHub organization (github.com/1x-technologies) with 24 repositories, most notably 1xgpt — a world-modeling challenge for humanoid robots — alongside Halodi robot URDF models, ROS2 examples for the EVE robot, and robotics infrastructure tools. 1X does not publish a public hosted API or developer SDK; engagement is via product purchase, research challenges, and open-source code.
finops:
- has_sources: false
  method: generated
  name: 1X Technologies Finops
  primary_unit: ''
  service_category: API
  slug: 1x-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/1x-technologies.png
layout: provider
modified: '2026-07-25'
name: 1X Technologies
nav: Providers
network: true
overview: '1X Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Humanoid Robots, Consumer Robotics, Home Robotics, and Embodied AI.


  1X Technologies'' developer surface includes YouTube channel, engineering blog, and 17 more developer resources.'
plans:
- name: 1X Technologies Plans Pricing
  plan_count: 1
  slug: 1x-technologies-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: 1X Technologies Rate Limits
  slug: 1x-technologies-rate-limits
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/1x-technologies/1x-technologies-2026-06-20T162615.png
security:
- kind: domain-security
  name: 1X Technologies Domain Security
  slug: 1x-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: 1x-technologies
tags:
- Robotics
- Humanoid Robots
- Consumer Robotics
- Home Robotics
- Embodied AI
- World Models
- NEO
- EVE
- ROS 2
- Manufacturing
- Open Source
- 1xgpt
website: https://www.1x.tech
---
