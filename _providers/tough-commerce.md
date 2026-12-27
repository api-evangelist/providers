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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for the Tough Commerce website, provided by the Wix platform and advertised in the site's llms.txt. It lets AI agents read business details, search site content an
  name: Tough Commerce Site MCP
  slug: site-mcp
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/tough-commerce/changelog/tough-commerce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tough-commerce-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tough-commerce/llms/tough-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tough-commerce-llms.txt
- group: agent
  href: https://artifacts.apis.io/tough-commerce/mcp/tough-commerce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tough-commerce-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tough-commerce/well-known/tough-commerce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tough-commerce-well-known.yml
- group: other
  href: https://artifacts.apis.io/tough-commerce/hosts/tough-commerce-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tough-commerce-hosts.yml
- group: build
  href: https://artifacts.apis.io/tough-commerce/integrations/tough-commerce-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tough-commerce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tough-commerce/vendors/tough-commerce-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tough-commerce-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tough-commerce/security/tough-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tough-commerce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toughcommerce.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.toughcommerce.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.toughcommerce.com/blog/categories/release-notes
- group: commercial
  title: ''
  type: Pricing
  url: https://www.toughcommerce.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toughcommerce.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toughcommerce.com/supplier-terms
- group: operate
  title: ''
  type: Support
  url: https://support.toughcommerce.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.toughcommerce.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.toughcommerce.com/free-trial
- group: build
  title: ''
  type: Integrations
  url: https://www.toughcommerce.com/integrations
- group: company
  title: ''
  type: Partners
  url: https://www.toughcommerce.com/partnerships
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.toughcommerce.com/privacy-policy
created: '2026-12-24'
description: Tough Commerce (Tough Commerce Inc., formerly Brokrete; Y Combinator Winter 2020) builds quote-to-cash job management software for asset-based construction businesses such as volumetric concrete, concrete pumping, aggregate hauling and hydrovac excavation. The platform covers customer ordering, scheduling and dispatch, an operator/driver field app, e-tickets, invoicing, AR automation, sales tax and payments through Stripe, and the company claims ERP, QuickBooks, Sage, fleet and telematics integrations. It publishes no public API documentation; its Wix-hosted website advertises a site-visitor MCP endpoint in its llms.txt.
image: https://static.wixstatic.com/media/a1831c_3088d71104af40418e1c17c590c5ffe0~mv2.png/v1/fill/w_2500,h_1329,al_c/a1831c_3088d71104af40418e1c17c590c5ffe0~mv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.toughcommerce.com; 10 tools listed.
  name: Tough Commerce site MCP (Wix Site Visitor Assistant)
  slug: site-visitor-assistant-for-site-tough-commerce-https-www-toughcommerce-com-api-mcp
modified: '2026-12-24'
name: Tough Commerce
nav: Providers
network: true
overview: 'Tough Commerce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction Management, Scheduling, Dispatch, Field Operations, and Billing.


  Tough Commerce''s developer surface includes changelog, engineering blog, pricing, support, signup flow, and 15 more developer resources.'
plans:
- name: Tough Commerce Plans Pricing
  plan_count: 0
  slug: tough-commerce-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Tough Commerce Rate Limits
  slug: tough-commerce-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 20.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 85.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tough Commerce Domain Security
  slug: tough-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tough-commerce
tags:
- Construction Management
- Scheduling
- Dispatch
- Field Operations
- Billing
- Finance
- Customer Ordering
- Equipment‑Based Construction
website: https://www.toughcommerce.com/
---
