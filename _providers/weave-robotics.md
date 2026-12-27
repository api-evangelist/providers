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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/weave-robotics/plans/weave-robotics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weave-robotics-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/weave-robotics/hosts/weave-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weave-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/weave-robotics/vendors/weave-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/weave-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/weave-robotics/security/weave-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weave-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.weaverobotics.com
- group: company
  title: ''
  type: Blog
  url: https://www.weaverobotics.com/stories
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weaverobotics.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.weaverobotics.com/isaac-1
- group: company
  title: ''
  type: Careers
  url: https://www.weaverobotics.com/careers
- group: company
  title: ''
  type: About
  url: https://www.weaverobotics.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weave-robotics
- group: company
  title: ''
  type: Twitter
  url: https://x.com/weaverobotics
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/@weaverobotics
coverage:
  checked: '2026-12-24'
  detail: Weave sells Isaac home robots controlled only through an iOS companion app; weaverobotics.com links no docs, developer or API pages (/docs, /developers and /api all return 404), it has no GitHub org, and no SDK is on npm or PyPI.
  evidence:
  - status: 200
    url: https://www.weaverobotics.com
  - status: 404
    url: https://www.weaverobotics.com/docs
  - status: 404
    url: https://www.weaverobotics.com/developers
  - status: 404
    url: https://www.weaverobotics.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Weave Robotics, Inc. is a San Francisco company building practical home robots. Isaac 0 is a stationary laundry-folding robot shipping to households across California, controlled through an iOS companion app, and Isaac 1 is a more capable general home robot that tidies and organizes, with first shipments planned for fall 2026. Both are sold to home customers as a monthly subscription or an up-front purchase, with commercial use handled through sales. Weave is backed by Y Combinator and publishes no public developer API, SDK or machine-readable contract.
image: https://weaverobotics.com/og-image.jpg
layout: provider
modified: '2026-12-24'
name: Weave Robotics
nav: Providers
network: true
overview: 'Weave Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Home Robots, Consumer Hardware, and Laundry.


  Weave Robotics'' developer surface includes engineering blog, pricing, YouTube channel, and 10 more developer resources.'
plans:
- name: Weave Robotics Plans Pricing
  plan_count: 2
  slug: weave-robotics-plans-pricing
random_paper: 10
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Weave Robotics Domain Security
  slug: weave-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: weave-robotics
tags:
- Company
- Robotics
- Home Robots
- Consumer Hardware
- Laundry
- Automation
website: https://www.weaverobotics.com
---
