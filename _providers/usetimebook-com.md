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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/usetimebook-com/llms/usetimebook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usetimebook-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usetimebook-com/well-known/usetimebook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usetimebook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usetimebook-com/hosts/usetimebook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usetimebook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usetimebook-com/vendors/usetimebook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usetimebook-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://usetimebook.com/blog/invoice-for-hours-worked-template
- group: auth
  href: https://artifacts.apis.io/usetimebook-com/security/usetimebook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usetimebook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usetimebook.com/
- group: docs
  title: ''
  type: Documentation
  url: https://usetimebook.com/docs/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usetimebook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usetimebook.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://usetimebook.com/register
- group: start
  title: ''
  type: Login
  url: https://usetimebook.com/login
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript and contain no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://usetimebook.com/docs/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Timebook provides time tracking, invoicing, and bookkeeping solutions tailored for freelancers and solo LLCs. The platform lets users log hours via a web interface, terminal commands, or AI assistants, automatically generating invoices and preparing books for tax time. It offers features like expense categorization, tax filing assistance, and integrations with payment systems, aiming to simplify financial management for independent professionals.
image: https://usetimebook.com/og-image.png
layout: provider
modified: '2026-11-27'
name: Timebook
nav: Providers
network: true
overview: 'Timebook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Time Tracking, Invoicing, Bookkeeping, and Freelancers.


  Timebook''s developer surface includes engineering blog, documentation, signup flow, and 9 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.91
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Timebook Domain Security
  slug: usetimebook-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: usetimebook-com
tags:
- Company
- Time Tracking
- Invoicing
- Bookkeeping
- Freelancers
website: https://usetimebook.com/
---
