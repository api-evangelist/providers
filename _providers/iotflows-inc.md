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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/iotflows-inc/plans/iotflows-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iotflows-inc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/iotflows-inc/llms/iotflows-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iotflows-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/iotflows-inc/hosts/iotflows-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iotflows-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/iotflows-inc/vendors/iotflows-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iotflows-inc-vendors.yml
- group: build
  href: https://artifacts.apis.io/iotflows-inc/packages/iotflows-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/iotflows-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/iotflows-inc/packages/iotflows-inc-packages.yml
  title: ''
  type: Packages
  url: packages/iotflows-inc-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.iotflows.com/learn/admin-and-installer/webhooks/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iotflows.com/policies/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.iotflows.com/company/support
- group: auth
  title: ''
  type: Security
  url: https://www.iotflows.com/company/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iotflows.com/policies/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iotflows.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.iotflows.com/learn/iotflows-basics/sign-in/
- group: company
  title: ''
  type: Blog
  url: https://www.iotflows.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.iotflows.com/docs/admin/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iotflows.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iotflows
- group: auth
  href: https://artifacts.apis.io/iotflows-inc/security/iotflows-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iotflows-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iotflows.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.iotflows.com/
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: IoTFlows provides a real-time manufacturing intelligence platform that monitors machines with plug‑and‑play sensors or custom integrations to any PLC, robot or sensor. It turns data into utilization, downtime, OEE, production scheduling and maintenance workflows, helping manufacturers reduce unplanned downtime and improve operational efficiency.
image: https://www.iotflows.com/images/og-image.png
layout: provider
modified: '2026-12-17'
name: IoTFlows Inc
nav: Providers
network: true
overview: 'IoTFlows Inc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Manufacturing, Real-Time, and Analytics.


  IoTFlows Inc''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: IoTFlows Inc Plans Pricing
  plan_count: 5
  slug: iotflows-inc-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 27.9
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: IoTFlows Inc Domain Security
  slug: iotflows-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iotflows-inc
tags:
- Company
- IoT
- Manufacturing
- Real-Time
- Analytics
website: https://www.iotflows.com/
---
