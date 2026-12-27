---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ami-labs/plans/ami-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ami-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ami-labs/rate-limits/ami-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ami-labs-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/ami-labs/packages/ami-labs-packages.yml
  title: ''
  type: Packages
  url: packages/ami-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/ami-labs/security/ami-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ami-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amilabs.xyz
- group: company
  title: ''
  type: Blog
  url: https://amilabs.xyz/updates
- group: agent
  href: https://artifacts.apis.io/ami-labs/llms/ami-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ami-labs-llms.txt
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/ami
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@amilabs.xyz
- group: company
  title: ''
  type: Press
  url: mailto:press@amilabs.xyz
coverage:
  checked: '2026-08-17'
  detail: AMI Labs is a pre-product research lab whose entire web presence is two pages — its own sitemap.xml declares exactly https://amilabs.xyz and https://amilabs.xyz/updates — with no docs, no developer host in DNS, and a single March 2026 launch post that names no API, model release, or open-source repository.
  evidence:
  - status: 200
    url: https://amilabs.xyz/sitemap.xml
  - status: 404
    url: https://amilabs.xyz/openapi.json
  - status: 404
    url: https://amilabs.xyz/.well-known/agent-card.json
  - status: 404
    url: https://amilabs.xyz/docs
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'AMI Labs is a frontier AI research lab building intelligent systems that understand the real world. The lab develops world models trained with self-supervised learning on continuous, high-dimensional sensor data (cameras and other sensors), aiming for AI with persistent memory, reasoning and planning, and controllable, safety-oriented behavior. Targeted applications span industrial process control, automation, wearable devices, robotics, and healthcare. Founded by Yann LeCun as Executive Chairman with Alexandre LeBrun as CEO, AMI Labs launched officially on 2026-03-10 with a $1.03B USD round co-led by Cathay Innovation, Greycroft, Hiro Capital, HV Capital, and Bezos Expeditions, and operates from Paris, New York, Montreal, and Singapore. The lab operates as a research organization and publishes no public developer platform, API, SDKs, documentation, or machine-readable contract: amilabs.xyz is a two-page site whose own sitemap declares only / and /updates, and every OpenAPI,
  GraphQL, MCP, A2A and /.well-known/ discovery path probed on it returns HTTP 404.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ami-labs.png
layout: provider
modified: '2026-08-17'
name: AMI Labs
nav: Providers
network: true
overview: 'AMI Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Artificial Intelligence, Machine Learning, and World Models.


  AMI Labs'' developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: AMI Labs Plans Pricing
  plan_count: 0
  slug: ami-labs-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: AMI Labs Rate Limits
  slug: ami-labs-rate-limits
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.37
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ami-labs/ami-labs-2026-07-25T200053.png
security:
- kind: domain-security
  name: AMI Labs Domain Security
  slug: ami-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ami-labs
tags:
- Company
- Ai Enterprise Software
- Artificial Intelligence
- Machine Learning
- World Models
- AI Research
- Robotics
- Automation
website: https://amilabs.xyz
---
