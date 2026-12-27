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
    agent_skills: partial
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing inventory of assets, devices and tools.
  name: Mango Inventory API
  slug: mango-inventory-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mangoinventory-com/plans/mangoinventory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mangoinventory-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mangoinventory-com/llms/mangoinventory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mangoinventory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mangoinventory-com/well-known/mangoinventory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mangoinventory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mangoinventory-com/hosts/mangoinventory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mangoinventory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mangoinventory-com/vendors/mangoinventory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mangoinventory-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://mangoinventory.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mangoinventory.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mangoinventory.com/en/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://mangoinventory.com/en/docs/erste-schritte
- group: auth
  href: https://artifacts.apis.io/mangoinventory-com/security/mangoinventory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mangoinventory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mangoinventory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mangoinventory.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.mangoinventory.com
- group: start
  title: ''
  type: SignUp
  url: https://app.mangoinventory.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.mangoinventory.com
- group: commercial
  title: ''
  type: Pricing
  url: https://mangoinventory.com/#preise
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mangoinventory.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-17'
  detail: Documentation pages are HTML rendered by JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://mangoinventory.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Mango Inventory provides inventory management for organizations with large inventories, offering features like loan via scanning, defect reporting, and Excel import. It targets businesses needing a streamlined, no‑Excel‑chaos solution, with a free test up to 50 items. The service is operated by Mango Ventures GmbH in Zürich, Switzerland, and supports multiple languages.
image: https://mangoinventory.com/og.png
layout: provider
modified: '2026-11-17'
name: Mango Inventory
nav: Providers
network: true
overview: 'Mango Inventory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Inventory, Software-as-a-Service, Asset Management, German, and Switzerland.


  Mango Inventory''s developer surface includes getting-started guide, documentation, signup flow, pricing, and 13 more developer resources.'
plans:
- name: Mango Inventory Plans Pricing
  plan_count: 3
  slug: mangoinventory-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 23.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mangoinventory-com/mangoinventory-com-2026-12-08T225926.png
security:
- kind: domain-security
  name: Mango Inventory Domain Security
  slug: mangoinventory-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mangoinventory-com
tags:
- Inventory
- Software-as-a-Service
- Asset Management
- German
- Switzerland
website: https://mangoinventory.com/
---
