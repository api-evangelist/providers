---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/freedominvoice-com/plans/freedominvoice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freedominvoice-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/freedominvoice-com/llms/freedominvoice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freedominvoice-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/freedominvoice-com/well-known/freedominvoice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freedominvoice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/freedominvoice-com/hosts/freedominvoice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freedominvoice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freedominvoice-com/vendors/freedominvoice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freedominvoice-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freedominvoice.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freedominvoice.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/freedominvoice-com/security/freedominvoice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freedominvoice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freedominvoice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.freedominvoice.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freedominvoice.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.freedominvoice.com/about/
- group: learn
  title: ''
  type: Academy
  url: https://www.freedominvoice.com/academy/
- group: build
  title: ''
  type: Tools
  url: https://www.freedominvoice.com/tools/
coverage:
  checked: '2026-11-09'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.freedominvoice.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Pocket Invoice offers free online invoicing software and guides for freelancers, contractors and small businesses. It provides unlimited invoices, multi-company support, custom PDFs, and mobile apps for iOS and Android, all at no cost. The platform also includes business tools, an academy, and practical guides to help users manage day‑to‑day invoicing and financial records.
image: https://www.freedominvoice.com/assets/og-cover-1200x630.png
layout: provider
modified: '2026-11-08'
name: Pocket Invoice
nav: Providers
network: true
overview: 'Pocket Invoice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, Invoice Maker, Small Business, Freelancers, and Contractors.


  Pocket Invoice''s developer surface includes documentation, pricing, getting-started guide, academy / training, tooling, and 9 more developer resources.'
plans:
- name: Pocket Invoice Plans Pricing
  plan_count: 1
  slug: freedominvoice-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.42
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freedominvoice-com/freedominvoice-com-2026-12-08T210746.png
security:
- kind: domain-security
  name: Pocket Invoice Domain Security
  slug: freedominvoice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freedominvoice-com
tags:
- Invoicing
- Invoice Maker
- Small Business
- Freelancers
- Contractors
- Blue‑collar
- Business Tools
- Templates
website: https://freedominvoice.com/
---
