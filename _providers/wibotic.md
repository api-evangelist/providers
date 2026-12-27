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
api_count: 1
apis:
- description: 'Per WiBotic''s FAQ, its wireless power hardware ships with the browser-based Control Panel and two APIs at no additional charge: the Network API, a way to programmatically access and control the chargi'
  name: WiBotic Network API
  slug: wibotic-network-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/wibotic/conformance/wibotic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wibotic-conformance.yml
- group: other
  href: https://artifacts.apis.io/wibotic/hosts/wibotic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wibotic-hosts.yml
- group: build
  href: https://artifacts.apis.io/wibotic/packages/wibotic-packages.yml
  title: ''
  type: SDKs
  url: packages/wibotic-packages.yml
- group: build
  href: https://artifacts.apis.io/wibotic/packages/wibotic-packages.yml
  title: ''
  type: Packages
  url: packages/wibotic-packages.yml
- group: auth
  href: https://artifacts.apis.io/wibotic/security/wibotic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wibotic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wibotic.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wibotic.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.wibotic.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wibotic.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wibotic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wibotic-inc-
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wibotic
- group: company
  title: ''
  type: Careers
  url: https://www.wibotic.com/careers/
coverage:
  checked: '2026-12-25'
  detail: WiBotic's FAQ says its chargers ship with a Network API and a CAN-bus Onboard API, and Commander exposes its data via a RESTful API, but no reference, base URL or OpenAPI/AsyncAPI contract is published on wibotic.com or in the wibotic GitHub org; the documentation goes to hardware customers.
  evidence:
  - status: 200
    url: https://www.wibotic.com/learn/faq/
  - status: 200
    url: https://www.wibotic.com/products/software/
  - status: 200
    url: https://www.wibotic.com/
  - status: 200
    url: https://github.com/wibotic
  reason: customer-only-docs
  state: gated
created: '2026-12-25'
description: WiBotic is a Seattle-based company that builds wireless autonomous charging and power management systems for robots, drones, and other mobile devices. Its hardware (transmitters, receivers, and kits) charges aerial, mobile, and space robots without docking connectors, and its Commander software, offered as SaaS installed locally or in the cloud, gives a fleet-wide view of charging status, keeps a log of every charge cycle, and pushes staged firmware updates. WiBotic publishes open-source ROS/CAN connectors and Gazebo simulation plugins on GitHub.
image: https://www.wibotic.com/wp-content/uploads/Jackal_Wibotic_Construction-11-scaled.jpg
layout: provider
modified: '2026-12-25'
name: WiBotic
nav: Providers
network: true
overview: 'WiBotic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Wireless Charging, Drones, and Power Management.


  WiBotic''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: WiBotic Plans Pricing
  plan_count: 0
  slug: wibotic-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: WiBotic Rate Limits
  slug: wibotic-rate-limits
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 13.2
      score: 8.0
      weight: 0.15
    base: 14.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WiBotic Domain Security
  slug: wibotic-domain-security
  summary_line: TLSv1.3
slug: wibotic
tags:
- Company
- Robotics
- Wireless Charging
- Drones
- Power Management
- Fleet Management
- Hardware
website: https://www.wibotic.com/
---
