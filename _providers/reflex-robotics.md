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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/reflex-robotics/hosts/reflex-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reflex-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/reflex-robotics/vendors/reflex-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reflex-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reflex-robotics/security/reflex-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reflex-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reflexrobotics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reflexrobotics.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reflexrobotics.com/terms
- group: company
  title: ''
  type: Careers
  url: https://www.reflexrobotics.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reflexrobotics/
- group: other
  title: ''
  type: X
  url: https://twitter.com/reflexrobot
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@reflexrobotics
coverage:
  checked: '2026-12-23'
  detail: Reflex Robotics sells wheeled humanoid robots through a "Get in touch" contact form; its site (homepage, careers, privacy, terms) links no docs, developer portal, SDK or GitHub org, and /docs, /llms.txt, api-host contract paths and github.com/reflexrobotics all miss.
  evidence:
  - status: 200
    url: https://www.reflexrobotics.com/
  - status: 404
    url: https://www.reflexrobotics.com/docs
  - status: 404
    url: https://www.reflexrobotics.com/llms.txt
  - status: 200
    url: https://www.reflexrobotics.com/careers
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Reflex Robotics builds general-purpose wheeled humanoid robots for industrial operations such as warehouses and factories. Its platform combines production-grade hardware, a real-time supervised reliability layer for predictable recovery, and Reflex Intelligence AI policies that learn from supervised work on the job, and it deploys into existing operations using the customer's carts, scanners and touchscreens. Backed by Khosla Ventures. The company publishes no public developer API.
image: https://www.reflexrobotics.com/Reflex_Web_Link_Image_V6.png
layout: provider
modified: '2026-12-23'
name: Reflex Robotics
nav: Providers
network: true
overview: 'Reflex Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Humanoid Robots, Industrial Automation, and Artificial Intelligence.


  Reflex Robotics'' developer surface includes YouTube channel and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.31
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reflex Robotics Domain Security
  slug: reflex-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: reflex-robotics
tags:
- Company
- Robotics
- Humanoid Robots
- Industrial Automation
- Artificial Intelligence
- Warehouse Automation
- Manufacturing
website: https://reflexrobotics.com/
---
