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
  href: https://artifacts.apis.io/l5-automation/hosts/l5-automation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/l5-automation-hosts.yml
- group: other
  href: https://artifacts.apis.io/l5-automation/vendors/l5-automation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/l5-automation-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.l5automation.com/team
- group: auth
  href: https://artifacts.apis.io/l5-automation/security/l5-automation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/l5-automation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.l5automation.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.l5automation.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: L5 Automation provides advanced robotics and automation solutions for industrial and commercial applications. Their platform integrates hardware, software, and AI-driven analytics to streamline manufacturing processes, improve efficiency, and reduce operational costs. The company offers customizable robotic arms, conveyor systems, and a cloud-based management console that enables real-time monitoring, predictive maintenance, and seamless integration with existing enterprise resource planning (ERP) systems. L5 Automation serves sectors such as automotive, electronics, food processing, and logistics, delivering end-to-end automation services from consulting and system design to installation, training, and ongoing support.
image: http://static1.squarespace.com/static/627574ed32603761eb65ec2a/t/627db05d58cbcc0e8e78f997/1652404317083/L5+Logo.png?format=1500w
layout: provider
modified: '2026-12-05'
name: L5 Automation
nav: Providers
network: true
overview: L5 Automation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automation, Artificial Intelligence, and Manufacturing.
random_paper: 15
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/l5-automation/l5-automation-2026-12-08T223741.png
security:
- kind: domain-security
  name: L5 Automation Domain Security
  slug: l5-automation-domain-security
  summary_line: TLSv1.3 · HSTS
slug: l5-automation
tags:
- Company
- Robotics
- Automation
- Artificial Intelligence
- Manufacturing
website: https://www.l5automation.com/
---
