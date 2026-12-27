---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Invoice Badger MCP API provides programmatic access to invoicing, clients, and payments.
  name: Invoice Badger MCP API
  slug: invoice-badger-mcp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/invoicebadger-com/plans/invoicebadger-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoicebadger-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/invoicebadger-com/llms/invoicebadger-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoicebadger-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/invoicebadger-com/well-known/invoicebadger-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/invoicebadger-com-security.txt
- group: agent
  href: https://artifacts.apis.io/invoicebadger-com/well-known/invoicebadger-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invoicebadger-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/invoicebadger-com/hosts/invoicebadger-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invoicebadger-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/invoicebadger-com/vendors/invoicebadger-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invoicebadger-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invoicebadger.com/terms
- group: auth
  title: ''
  type: Security
  url: https://invoicebadger.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://invoicebadger.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invoicebadger.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://invoicebadger.com/pricing
- group: start
  title: ''
  type: Login
  url: https://invoicebadger.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://invoicebadger.com/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://invoicebadger.com/blog
- group: auth
  href: https://artifacts.apis.io/invoicebadger-com/security/invoicebadger-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invoicebadger-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invoicebadger-com/security/invoicebadger-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicebadger-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invoicebadger.com/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found despite probing API host and docs.
  evidence:
  - status: 0
    url: https://api.invoicebadger.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Moonlathe Technologies Ltd operates Invoice Badger, a UK‑based invoicing service for freelancers and small businesses. It provides a web app and an MCP API that lets users log hours, generate invoices, and share links with clients. The platform offers a free tier and a Pro subscription with custom branding, PDF downloads, and multiple themes. It emphasizes simplicity, weekly invoicing, and integrates with various MCP clients.
image: https://invoicebadger.com/og.png?v=3
layout: provider
modified: '2026-11-12'
name: Moonlathe Technologies Ltd
nav: Providers
network: true
overview: 'Moonlathe Technologies Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, Freelancers, United Kingdom, Software-as-a-Service, and MCP.


  Moonlathe Technologies Ltd''s developer surface includes pricing, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Moonlathe Technologies Ltd Plans Pricing
  plan_count: 3
  slug: invoicebadger-com-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 25.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invoicebadger-com/invoicebadger-com-2026-12-08T221118.png
security:
- kind: domain-security
  name: Moonlathe Technologies Ltd Domain Security
  slug: invoicebadger-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Moonlathe Technologies Ltd Vulnerability Disclosure
  slug: invoicebadger-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: invoicebadger-com
tags:
- Invoicing
- Freelancers
- United Kingdom
- Software-as-a-Service
- MCP
website: https://invoicebadger.com/
---
