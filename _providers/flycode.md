---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/flycode/integrations/flycode-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flycode-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/flycode/plans/flycode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flycode-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/flycode/llms/flycode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flycode-llms.txt
- group: agent
  href: https://artifacts.apis.io/flycode/mcp/flycode-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flycode-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flycode/well-known/flycode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flycode-well-known.yml
- group: other
  href: https://artifacts.apis.io/flycode/hosts/flycode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flycode-hosts.yml
- group: other
  href: https://artifacts.apis.io/flycode/vendors/flycode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flycode-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flycode/security/flycode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flycode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flycode.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flycode.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flycode.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://help.flycode.com/
- group: company
  title: ''
  type: Blog
  url: https://www.flycode.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flycode.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.flycode.com/
- group: auth
  title: ''
  type: Security
  url: https://www.flycode.com/policy/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flycode.com/policy/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flycode.com/policy/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.flycode.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flycodehq/
created: '2026-12-16'
description: FlyCode is an AI-powered failed payment recovery (dunning) platform for subscription SaaS and eCommerce businesses, backed by Y Combinator. It connects to billing and payment platforms such as Stripe Billing, Shopify, Braintree/PayPal, Recharge and Skio, and uses smart retries, backup payment methods, recovery email and SMS outreach and reactivation flows to reduce involuntary churn and recover subscription revenue. Its documentation covers integrations, recovery engine architecture and decline-code references; no public developer API is documented.
image: https://framerusercontent.com/images/8VS9BG23WfSrtICQk7b2thSsxUU.png
layout: provider
mcp_servers:
- description: Documentation MCP server for FlyCode, served by the GitBook docs platform at docs.flycode.com. It lets agents search, read, and ask questions about the FlyCode documentation. It is a docs-only server;
  name: FlyCode Docs MCP Server
  slug: flycode-docs-mcp-server
modified: '2026-12-16'
name: FlyCode
nav: Providers
network: true
overview: 'FlyCode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Failed Payment Recovery, Dunning, and Subscription.


  FlyCode''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: FlyCode Plans Pricing
  plan_count: 1
  slug: flycode-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 19.5
      score: 20.8
      weight: 0.15
    base: 21.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FlyCode Domain Security
  slug: flycode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flycode
tags:
- Company
- Payments
- Failed Payment Recovery
- Dunning
- Subscription
- Churn
- Software-as-a-Service
- E-Commerce
- Stripe
website: https://www.flycode.com
---
