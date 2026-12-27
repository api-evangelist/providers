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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/alacartesaas/hosts/alacartesaas-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alacartesaas-hosts.yml
- group: other
  href: https://artifacts.apis.io/alacartesaas/vendors/alacartesaas-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alacartesaas-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alacartesaas/security/alacartesaas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alacartesaas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alacartesaas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://alacartesaas.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://alacartesaas.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://alacartesaas.com/login
coverage:
  checked: '2026-10-15'
  detail: The provider's website returns a JavaScript shell with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://alacartesaas.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-15'
description: A La Carte SaaS provides a secure, AI‑powered financial comparison platform for utilities, mortgage, insurance and other financial products in Ireland. It offers real‑time data, consumer apps and broker tools to help advisors sell and retain customers, with a focus on transparency and streamlined decision‑making.
image: https://alacartesaas.com/lovable-uploads/ad9d4953-fc6b-46cc-9f5d-b2c21d601132.png
layout: provider
modified: '2026-10-15'
name: OneBill Utilities
nav: Providers
network: true
overview: 'OneBill Utilities is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Comparison, Software-as-a-Service, and Ireland.


  OneBill Utilities'' developer surface includes documentation, getting-started guide, signup flow, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alacartesaas/alacartesaas-2026-11-03T120605.png
security:
- kind: domain-security
  name: OneBill Utilities Domain Security
  slug: alacartesaas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alacartesaas
tags:
- Company
- Finance
- Comparison
- Software-as-a-Service
- Ireland
website: https://alacartesaas.com/
---
