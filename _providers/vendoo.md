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
api_count: 1
apis:
- description: 'The Vendoo API is in closed beta. Vendoo describes it as REST APIs for inventory, accounts, listings and marketplace integrations, plus webhook support for real-time events, for developers, resellers '
  name: Vendoo API
  slug: vendoo-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/vendoo/well-known/vendoo-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vendoo-help-security.txt
- group: commercial
  href: https://artifacts.apis.io/vendoo/plans/vendoo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vendoo-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vendoo/llms/vendoo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vendoo-llms.txt
- group: agent
  href: https://artifacts.apis.io/vendoo/well-known/vendoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vendoo-well-known.yml
- group: other
  href: https://artifacts.apis.io/vendoo/hosts/vendoo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vendoo-hosts.yml
- group: build
  href: https://artifacts.apis.io/vendoo/integrations/vendoo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vendoo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vendoo/vendors/vendoo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vendoo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vendoo/security/vendoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendoo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vendoo.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.vendoo.co/
- group: company
  title: ''
  type: Blog
  url: https://blog.vendoo.co
- group: commercial
  title: ''
  type: Pricing
  url: https://vendoo.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vendoo.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vendoo.co/terms
- group: operate
  title: ''
  type: Support
  url: https://help.vendoo.co/en/
- group: start
  title: ''
  type: SignUp
  url: https://web.vendoo.co/register
- group: start
  title: ''
  type: Login
  url: https://web.vendoo.co/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vendoo
- group: company
  title: ''
  type: Partners
  url: https://www.vendoo.co/partners
created: '2026-12-24'
description: Vendoo offers a cross‑listing platform that enables online resellers to list and manage inventory across multiple marketplaces from a single dashboard. The service includes features such as automated sale detection and delisting, bulk actions, inventory tools, analytics, and a mobile app for on‑the‑go management.
image: https://cdn.prod.website-files.com/5f89bd7b1a596e191546ab56/67b35976a168bfaf3a19d573_home-page-open-graphic-2.png
layout: provider
modified: '2026-12-24'
name: Vendoo
nav: Providers
network: true
overview: 'Vendoo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Crosslisting, Inventory, Reseller Tools, Marketplace Integration, and Mobile App.


  Vendoo''s developer surface includes engineering blog, pricing, support, signup flow, and 15 more developer resources.'
plans:
- name: Vendoo Plans Pricing
  plan_count: 4
  slug: vendoo-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 24.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vendoo Domain Security
  slug: vendoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vendoo
tags:
- Crosslisting
- Inventory
- Reseller Tools
- Marketplace Integration
- Mobile App
website: https://vendoo.co
---
