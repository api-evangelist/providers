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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/shogo/plans/shogo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shogo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/shogo/hosts/shogo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shogo-hosts.yml
- group: other
  href: https://artifacts.apis.io/shogo/vendors/shogo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shogo-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shogo.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://shogo.io/why-shogo/ease-of-setup/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.shogo.io/
- group: auth
  href: https://artifacts.apis.io/shogo/security/shogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shogo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shogo.io/
- group: operate
  title: ''
  type: Support
  url: https://support.shogo.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://shogo.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://shogo.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shogo.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shogo.io/privacy-policy
coverage:
  checked: '2026-11-16'
  detail: The main website renders only a JavaScript shell, providing no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://shogo.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: SHOGO provides cloud-based automation that transfers daily sales data from point‑of‑sale, property‑management and eCommerce systems into accounting platforms such as QuickBooks, Xero, Oracle NetSuite, and Sage Intacct. By connecting POS, online stores, and PMS to accounting software, SHOGO creates a single balanced entry each day, eliminating manual entry, reconciliation, and reporting effort. The service supports integrations with over 110 partners across 60 countries, offering a free trial and scalable solutions for retailers, restaurants, hotels, and other businesses seeking streamlined financial workflows.
image: https://shogo.io/og-image.png
layout: provider
modified: '2026-11-16'
name: SHOGO
nav: Providers
network: true
overview: 'SHOGO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Automation, POS Integration, and Software-as-a-Service.


  SHOGO''s developer surface includes getting-started guide, documentation, support, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: SHOGO Plans Pricing
  plan_count: 2
  slug: shogo-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SHOGO Domain Security
  slug: shogo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shogo
tags:
- Company
- Accounting
- Automation
- POS Integration
- Software-as-a-Service
website: https://shogo.io/
---
