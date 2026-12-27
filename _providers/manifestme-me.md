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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/manifestme-me/plans/manifestme-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manifestme-me-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/manifestme-me/llms/manifestme-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manifestme-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/manifestme-me/well-known/manifestme-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manifestme-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/manifestme-me/hosts/manifestme-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manifestme-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/manifestme-me/vendors/manifestme-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manifestme-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manifestme.me/terms
- group: operate
  title: ''
  type: Support
  url: https://manifestme.me/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manifestme.me/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://manifestme.me/help/plans-and-trial
- group: start
  title: ''
  type: Login
  url: https://manifestme.me/login
- group: company
  title: ''
  type: Blog
  url: https://manifestme.me/blog
- group: auth
  href: https://artifacts.apis.io/manifestme-me/security/manifestme-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manifestme-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manifestme.me/
coverage:
  checked: '2026-11-18'
  detail: No public API documentation or machine‑readable contract was found on the provider's domain or discovered hosts.
  evidence:
  - status: no-response
    url: https://api.manifestme.me/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: Manifest is a home inventory app that helps users catalog their belongings for insurance claims. It offers AI-powered item recognition, receipt capture, warranty tracking, and recall alerts. Users can create detailed inventories with photos, export data, and receive notifications about warranties and product recalls. The service provides a free trial, subscription plans, and integrates with ChatGPT and Claude for queries.
image: https://manifestme.me/og-image.png
layout: provider
modified: '2026-11-17'
name: Manifest
nav: Providers
network: true
overview: 'Manifest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Inventory, Insurance, Artificial Intelligence, Mobile App, and Inventory.


  Manifest''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Manifest Plans Pricing
  plan_count: 2
  slug: manifestme-me-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 16.6
      score: 9.1
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manifestme-me/manifestme-me-2026-12-08T225931.png
security:
- kind: domain-security
  name: Manifest Domain Security
  slug: manifestme-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: manifestme-me
tags:
- Home Inventory
- Insurance
- Artificial Intelligence
- Mobile App
- Inventory
website: https://manifestme.me/
---
