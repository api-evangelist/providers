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
  href: https://artifacts.apis.io/tutor-intelligence/plans/tutor-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tutor-intelligence-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tutor-intelligence/security/tutor-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tutor-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tutorintelligence.com
- group: company
  title: ''
  type: Blog
  url: https://tutorintelligence.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tutorintelligence.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tutorintelligence.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.tutorintelligence.com/login
- group: operate
  title: ''
  type: Support
  url: https://tutorintelligence.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tutorintelligence
- group: other
  href: https://artifacts.apis.io/tutor-intelligence/privacy/tutor-intelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tutor-intelligence-privacy-policy.yml
created: '2026-07-17'
description: Tutor Intelligence builds AI-powered robotic workers for industrial and logistics operations, delivered as robots-as-a-service. Its flagship Cassie palletizing robot handles material-handling tasks — palletizing, depalletizing, and case picking — in warehouses and factories without facility retrofits, and a humanoid robot, Sonny, is slated for late 2026. The company pairs on-robot autonomy with a human-in-the-loop teleoperation and data model, priced per robot-hour with no long-term contracts, and is backed by Union Square Ventures. No public developer API, SDK, or documentation surface is published as of this profiling; the company's public GitHub organization hosts internal tooling and open-source forks rather than a first-party product API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tutor-intelligence.png
layout: provider
modified: '2026-07-21'
name: Tutor Intelligence
nav: Providers
network: true
overview: 'Tutor Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automation, Warehouse Automation, and Logistics.


  Tutor Intelligence''s developer surface includes engineering blog, pricing, support, and 7 more developer resources.'
plans:
- name: Tutor Intelligence Plans Pricing
  plan_count: 3
  slug: tutor-intelligence-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 15.1
      score: 7.6
      weight: 0.15
    base: 18.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tutor-intelligence/tutor-intelligence-2026-09-02T164553.png
security:
- kind: domain-security
  name: Tutor Intelligence Domain Security
  slug: tutor-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tutor-intelligence
tags:
- Company
- Robotics
- Automation
- Warehouse Automation
- Logistics
- Manufacturing
- Artificial Intelligence
- Robots-as-a-Service
website: https://tutorintelligence.com
---
