---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Server API v2.0 of a Jamespot.Pro platform: one endpoint (api.php) where the object (o: user, spot, article, link, global, taxonomy) and function (f: get, create, update, delete, list ...) are passed '
  name: Jamespot.Pro Server API
  slug: jamespot-pro-server-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/jamespot/plans/jamespot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jamespot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jamespot/conventions/jamespot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jamespot-conventions.yml
- group: agent
  href: https://artifacts.apis.io/jamespot/llms/jamespot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jamespot-llms.txt
- group: other
  href: https://artifacts.apis.io/jamespot/hosts/jamespot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jamespot-hosts.yml
- group: other
  href: https://artifacts.apis.io/jamespot/vendors/jamespot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jamespot-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jamespot/security/jamespot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jamespot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jamespot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://9a1120e4-1f36-4bae-a4e3-bcac554a89fc.usrfiles.com/ugd/9a1120_613493eed5474d65b9db2ad2682e1a1f.pdf
- group: company
  title: ''
  type: Blog
  url: https://jamespot.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://jamespot.com/help-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jamespot.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jamespot.com/politique-de-confidentialite/
- group: commercial
  title: ''
  type: Pricing
  url: https://jamespot.com/tarifs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Jamespot
created: '2026-11-24'
description: 'Jamespot is a French (sovereign, ISO 27001-certified) provider of collaborative software: an enterprise social network, intranet, office suite and generative-AI products (Safebrain, Safebot), sold per user with a monthly platform subscription. Each customer platform (Jamespot.Pro) exposes a server API v2.0 at a single RPC-style endpoint, https://[plateforme].jamespot.pro/api/api.php, addressed by object and function parameters and authenticated with a module ID and key, documented in a downloadable PDF; Jamespot also publishes TypeScript client packages on npm.'
image: https://jamespot.com/wp-content/uploads/2026/05/share.png
layout: provider
modified: '2026-11-24'
name: Jamespot
nav: Providers
network: true
overview: 'Jamespot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Enterprise Social Network, Intranet, and Digital Workplace.


  Jamespot''s developer surface includes documentation, engineering blog, support, pricing, and 10 more developer resources.'
plans:
- name: Jamespot Plans Pricing
  plan_count: 5
  slug: jamespot-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Jamespot Rate Limits
  slug: jamespot-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jamespot/jamespot-2026-12-08T221551.png
security:
- kind: authentication
  name: Jamespot Authentication
  slug: jamespot-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Jamespot Domain Security
  slug: jamespot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jamespot
tags:
- Company
- Collaboration
- Enterprise Social Network
- Intranet
- Digital Workplace
- Sovereign Cloud
- France
website: https://jamespot.com/
---
