---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server for product feeds, enabling agents to connect and retrieve product data.
  name: SKULayer MCP
  slug: skulayer-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/skulayer-com/plans/skulayer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skulayer-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/skulayer-com/authentication/skulayer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skulayer-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/skulayer-com/conformance/skulayer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skulayer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skulayer-com/llms/skulayer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skulayer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/skulayer-com/well-known/skulayer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skulayer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skulayer-com/hosts/skulayer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skulayer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skulayer-com/vendors/skulayer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skulayer-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://skulayer.com/security
- group: auth
  href: https://artifacts.apis.io/skulayer-com/security/skulayer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skulayer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skulayer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skulayer.com/docs/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://skulayer.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://skulayer.com/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://skulayer.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://skulayer.com/trust
- group: company
  title: ''
  type: Blog
  url: https://skulayer.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://skulayer.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skulayer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skulayer.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://skulayer.com/signup
coverage:
  detail: MCP documentation is rendered as a JavaScript SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://skulayer.com/docs/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: SKULayer Ltd provides agent‑readable product data optimization for online retailers. The platform connects to Shopify or any product feed, applies AI‑driven rules to clean and enrich data for Google Shopping, Meta, and other marketplaces. It offers free audits, rule‑based transformations, and supports retailers and agencies to improve feed quality, increase visibility, and reduce disapprovals. The service is UK‑registered, compliant with privacy standards, and integrates with Stripe and Shopify for payments.
image: https://skulayer.com/og/default.png
layout: provider
modified: '2026-11-24'
name: SKULayer Ltd
nav: Providers
network: true
overview: 'SKULayer Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Feed Optimization, Artificial Intelligence, and Retail.


  SKULayer Ltd''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: SKULayer Ltd Plans Pricing
  plan_count: 8
  slug: skulayer-com-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 33.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SKULayer Ltd Authentication
  slug: skulayer-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SKULayer Ltd Domain Security
  slug: skulayer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: skulayer-com
tags:
- Company
- E-Commerce
- Feed Optimization
- Artificial Intelligence
- Retail
website: https://skulayer.com/
---
