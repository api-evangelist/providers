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
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/kolecto/integrations/kolecto-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kolecto-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/kolecto/plans/kolecto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kolecto-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/kolecto/llms/kolecto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kolecto-llms.txt
- group: auth
  href: https://artifacts.apis.io/kolecto/well-known/kolecto-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kolecto-support-security.txt
- group: agent
  href: https://artifacts.apis.io/kolecto/well-known/kolecto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kolecto-well-known.yml
- group: other
  href: https://artifacts.apis.io/kolecto/hosts/kolecto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kolecto-hosts.yml
- group: other
  href: https://artifacts.apis.io/kolecto/vendors/kolecto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kolecto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kolecto/security/kolecto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kolecto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kolecto.fr/
- group: company
  title: ''
  type: Blog
  url: https://www.kolecto.fr/blog
- group: start
  title: ''
  type: Login
  url: https://app.kolecto.fr/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kolecto.fr/legal/politique-de-protection-des-donnees-personnelles
- group: operate
  title: ''
  type: Support
  url: https://support.kolecto.fr/fr/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kolecto.fr/legal/cgu
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kolecto.fr/tarifs
- group: build
  title: ''
  type: Integrations
  url: https://www.kolecto.fr/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.kolecto.fr/fr/collections/683288-nouveautes-kolecto
coverage:
  checked: '2026-11-24'
  detail: kolecto.fr markets a no-code integrations directory and app only; api.kolecto.fr answers 404 JSON at its root, with no docs, OpenAPI, or llms.txt published anywhere on its hosts.
  evidence:
  - status: 404
    url: https://api.kolecto.fr/
  - status: 404
    url: https://www.kolecto.fr/api
  - status: 404
    url: https://www.kolecto.fr/llms.txt
  - status: 200
    url: https://www.kolecto.fr/integrations
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Kolecto is a French business management SaaS for TPE/PME, independents and accountants, covering purchase and sales invoicing, banking and pre-accounting, treasury, and electronic invoicing as an approved platform (Plateforme Agréée) under the French e-invoicing reform. It is distributed with partner offers from Crédit Agricole and LCL and advertises 750+ integrations with banks, tills, accounting and CRM tools. No public developer API or documentation was found.
image: https://cdn.prod.website-files.com/6373b53b7e4adf70ce44cbd5/6a1ea75fd4ab09b6ba43ef61_Open%20Graph%20-%20Homepage%20Kolecto%20-%201200x630.avif
layout: provider
modified: '2026-11-24'
name: Kolecto
nav: Providers
network: true
overview: 'Kolecto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Invoicing, E-Invoicing, and Small Business.


  Kolecto''s developer surface includes engineering blog, support, pricing, changelog, and 13 more developer resources.'
plans:
- name: Kolecto Plans Pricing
  plan_count: 3
  slug: kolecto-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 23.8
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
  previous_composite: 23.6
  provenance: null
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
screenshot: https://apis.io/screenshots/kolecto/kolecto-2026-12-08T223247.png
security:
- kind: domain-security
  name: Kolecto Domain Security
  slug: kolecto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kolecto
tags:
- Company
- Accounting
- Invoicing
- E-Invoicing
- Small Business
- Fintech
- France
website: https://www.kolecto.fr/
---
