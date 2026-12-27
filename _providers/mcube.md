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
api_count: 1
apis:
- description: API documentation for Xsens motion tracking products as described in the software documentation.
  name: Xsens API
  slug: xsens-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mcube/plans/mcube-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcube-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mcube/llms/mcube-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcube-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xsens.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.xsens.com/support/request-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xsens.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.movella.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.xsens.com/get-started
- group: other
  href: https://artifacts.apis.io/mcube/hosts/mcube-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mcube-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcube/vendors/mcube-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mcube-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mcube/security/mcube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcube-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.movella.com/
coverage:
  detail: the company's own front door answers a browser with an anti-bot challenge, so nothing behind it is reachable by any reader
  evidence:
  - status: 403
    url: https://forgeglobal.com/mcube_stock/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: 'Movella is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-15'
name: Movella
nav: Providers
network: true
overview: 'Movella is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Motion Capture, Inertial Sensors, Robotics, Drones, and Health & Sports.


  Movella''s developer surface includes support, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: Movella Plans Pricing
  plan_count: 2
  slug: mcube-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.6
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Movella Domain Security
  slug: mcube-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mcube
tags:
- Motion Capture
- Inertial Sensors
- Robotics
- Drones
- Health & Sports
- Entertainment
- Industrial Automation
website: https://www.movella.com/
---
