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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation referenced in MCP upute page.
  name: Tražim Stan API
  slug: tra-im-stan
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/trazimstan-hr/conformance/trazimstan-hr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trazimstan-hr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trazimstan-hr/llms/trazimstan-hr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trazimstan-hr-llms.txt
- group: other
  href: https://artifacts.apis.io/trazimstan-hr/hosts/trazimstan-hr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trazimstan-hr-hosts.yml
- group: other
  href: https://artifacts.apis.io/trazimstan-hr/vendors/trazimstan-hr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trazimstan-hr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trazimstan.hr/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trazimstan.hr/privacy
- group: start
  title: ''
  type: Login
  url: https://trazimstan.hr/auth/login
- group: auth
  href: https://artifacts.apis.io/trazimstan-hr/security/trazimstan-hr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trazimstan-hr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trazimstan.hr/
- group: docs
  title: ''
  type: Documentation
  url: https://trazimstan.hr/about
- group: company
  title: ''
  type: About
  url: https://trazimstan.hr/about
- group: operate
  title: ''
  type: Contact
  url: https://trazimstan.hr/contact
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://trazimstan.hr/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Tražim Stan is a Croatian platform facilitating long‑term rental of real estate, connecting tenants and landlords securely and transparently. It verifies landlord identities, detects fraudulent listings, and offers end‑to‑end encrypted messaging, all free of charge and without data selling.
image: https://trazimstan.hr/og-image.png
layout: provider
modified: '2026-11-26'
name: Tražim Stan
nav: Providers
network: true
overview: 'Tražim Stan is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Rentals, Verification, Non-Profit, and Croatia.


  Tražim Stan''s developer surface includes documentation and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - croatia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tražim Stan Domain Security
  slug: trazimstan-hr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trazimstan-hr
tags:
- Real Estate
- Rentals
- Verification
- Non-Profit
- Croatia
website: https://trazimstan.hr/
---
