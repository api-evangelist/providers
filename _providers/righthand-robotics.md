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
- group: auth
  href: https://artifacts.apis.io/righthand-robotics/security/righthand-robotics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/righthand-robotics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/righthand-robotics/security/righthand-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/righthand-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://righthandrobotics.com
- group: start
  title: Partner Documentation Portal (login-gated)
  type: DeveloperPortal
  url: https://www.rhrdocs.com
- group: company
  title: The Latest — News & Blog
  type: Blog
  url: https://righthandrobotics.com/the-latest
- group: operate
  title: Contact / Request a Demo
  type: Support
  url: https://righthandrobotics.com/contact-us
- group: build
  title: RightHandRobotics on GitHub
  type: GitHubOrganization
  url: https://github.com/RightHandRobotics
- group: auth
  href: https://artifacts.apis.io/righthand-robotics/well-known/righthand-robotics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/righthand-robotics-security.txt
- group: agent
  href: https://artifacts.apis.io/righthand-robotics/well-known/righthand-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/righthand-robotics-well-known.yml
- group: auth
  title: Security policy / disclosure contact
  type: Security
  url: https://righthandrobotics.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/righthand-robotics/llms/righthand-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/righthand-robotics-llms.txt
created: '2026-07-17'
description: RightHand Robotics builds autonomous piece-picking robotic systems for order fulfillment. Its RightPick platform combines computer vision, machine learning, and adaptive grasping hardware to pick and place millions of SKUs at cycle times as fast as three seconds across e-commerce, pharmaceutical, apparel, health & beauty, and grocery operations. The company was surfaced as a portfolio company of GV, Menlo Ventures, and SoftBank Vision Fund. RightHand Robotics does not publish a public web API; integration, deployment, and operator documentation is provided to authorized customers and partners through a login-gated partner portal (rhrdocs.com). The public GitHub organization hosts open-source ROS packages and C control libraries for the earlier ReFlex robotic hand hardware rather than web-API client SDKs.
image: https://rh-robotics.transforms.svdcdn.com/production/assets/img/images/RP4_OG_image.jpg?w=1200&h=630&q=82&auto=format&fit=crop&dm=1706201730&s=247df7b17f0bd05250304b8ef816842b
layout: provider
modified: '2026-07-21'
name: RightHand Robotics
nav: Providers
network: true
overview: 'RightHand Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Warehouse Automation, and Order Fulfillment.


  RightHand Robotics'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 10.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/righthand-robotics/righthand-robotics-2026-09-02T153813.png
security:
- kind: domain-security
  name: RightHand Robotics Domain Security
  slug: righthand-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RightHand Robotics Vulnerability Disclosure
  slug: righthand-robotics-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: righthand-robotics
tags:
- Company
- Artificial Intelligence
- Robotics
- Warehouse Automation
- Order Fulfillment
- Piece Picking
- Logistics
- Machine Learning
website: http://righthandrobotics.com
---
