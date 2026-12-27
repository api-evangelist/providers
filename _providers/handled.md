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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/handled/hosts/handled-hosts.yml
  title: ''
  type: Hosts
  url: hosts/handled-hosts.yml
- group: build
  href: https://artifacts.apis.io/handled/integrations/handled-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/handled-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/handled/vendors/handled-vendors.yml
  title: ''
  type: Vendors
  url: vendors/handled-vendors.yml
- group: auth
  href: https://artifacts.apis.io/handled/security/handled-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handled-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itshandled.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.itshandled.ai/signup
- group: start
  title: Merchant Sign In
  type: Login
  url: https://merchant.itshandled.ai/login
- group: start
  title: 3PL Sign In
  type: Login
  url: https://warehouse.itshandled.ai/login
- group: start
  title: ''
  type: Demo
  url: https://itshandled.ai/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itshandled.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itshandled.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/itshandledai/
- group: other
  title: ''
  type: X
  url: https://x.com/itshandled
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/itshandledai/
- group: other
  title: ''
  type: Email
  url: mailto:audrey@itshandled.ai
created: '2026-12-16'
description: Handled (itshandled.ai) is a Y Combinator-backed (Summer 2024) startup building an AI teammate for consumer packaged goods (CPG) brands. It runs post-order operations such as orders, inventory, procurement and month-end close across the tools a team already uses (Shopify, Amazon, 3PL invoices, email, Slack and spreadsheets), answering questions, catching issues and doing the work based on the brand's own rules. It offers separate sign-in portals for merchants and for third-party logistics (3PL) warehouses. No public API or developer documentation is published.
image: https://itshandled.ai/handled-og.png
layout: provider
modified: '2026-12-16'
name: Handled
nav: Providers
network: true
overview: 'Handled is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Consumer Packaged Goods, and E-Commerce.


  Handled''s developer surface includes signup flow and 14 more developer resources.'
plans:
- name: Handled Plans Pricing
  plan_count: 0
  slug: handled-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Handled Rate Limits
  slug: handled-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Handled Domain Security
  slug: handled-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: handled
tags:
- Company
- Artificial Intelligence
- AI Agents
- Consumer Packaged Goods
- E-Commerce
- Inventory
- Order Management
- Logistics
- Y Combinator
website: https://itshandled.ai/
---
