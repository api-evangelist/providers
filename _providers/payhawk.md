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
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API for programmatic access to Payhawk spend management features including expenses, corporate cards, transactions, employees, custom fields, fund accounts, bank statements, and webhook subscr
  name: Payhawk API
  slug: payhawk-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/payhawk/security/payhawk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/payhawk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/payhawk/security/payhawk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/payhawk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/payhawk/security/payhawk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payhawk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payhawk.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.payhawk.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://payhawk.com/help/payhawk-for-developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payhawk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/payhawk
- group: other
  title: ''
  type: X
  url: https://x.com/payhawk
- group: company
  title: ''
  type: Blog
  url: https://payhawk.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://payhawk.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payhawk.com
- group: commercial
  href: https://artifacts.apis.io/payhawk/plans/payhawk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payhawk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/payhawk/rate-limits/payhawk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payhawk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/payhawk/finops/payhawk-finops.yml
  title: ''
  type: FinOps
  url: finops/payhawk-finops.yml
- group: design
  href: https://artifacts.apis.io/payhawk/json-ld/payhawk-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/payhawk-context.jsonld
- group: other
  href: https://artifacts.apis.io/payhawk/compliance/payhawk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/payhawk-compliance.yml
created: 2026-06-12
description: Payhawk is a spend management platform that enables finance teams to issue corporate cards, capture and manage expenses, process invoices, enforce budget controls, and integrate with ERP and accounting systems. The platform serves businesses across Europe, the US, and the UK in over 32 countries. Payhawk exposes a RESTful Developer API at https://api.payhawk.io/api/v3 that allows custom integrations over expenses, transactions, cards, employees, custom fields, fund accounts, and bank statements. The API is authenticated via API key, supports real-time webhooks for event-driven automation, and is rate-limited to 15 requests per second. The API is free to use for all Payhawk account holders, with no separate developer tier required.
finops:
- has_sources: false
  method: generated
  name: Payhawk Finops
  primary_unit: ''
  service_category: ''
  slug: payhawk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payhawk.png
jsonld:
- class_count: 12
  name: Payhawk Context
  property_count: 0
  slug: payhawk-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.payhawk.com over HTTP.
  name: Payhawk MCP Server
  slug: payhawk
modified: '2026-06-12'
name: Payhawk
nav: Providers
network: true
overview: 'Payhawk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Spend Management, Corporate Cards, Expense Management, Invoice Management, and Budget Controls.


  The Payhawk catalog on APIs.io includes 1 JSON-LD context.


  Payhawk''s developer surface includes documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Payhawk Plans Pricing
  plan_count: 3
  slug: payhawk-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Payhawk Rate Limits
  slug: payhawk-rate-limits
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    base: 25.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 26.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payhawk/payhawk-2026-06-20T191457.png
security:
- kind: domain-security
  name: Payhawk Domain Security
  slug: payhawk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Payhawk Vulnerability Disclosure
  slug: payhawk-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Payhawk Trust Center
  slug: payhawk-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CSA STAR
slug: payhawk
tags:
- Spend Management
- Corporate Cards
- Expense Management
- Invoice Management
- Budget Controls
- ERP Integration
- Accounts Payable
- Fintech
- Finance Automation
- Webhook
website: https://payhawk.com
---
