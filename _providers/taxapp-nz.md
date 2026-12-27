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
api_count: 1
apis:
- description: Provides API access to Tax App services as described in the Xero integration guide.
  name: Tax App API
  slug: tax-app-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/taxapp-nz/well-known/taxapp-nz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taxapp-nz-well-known.yml
- group: other
  href: https://artifacts.apis.io/taxapp-nz/hosts/taxapp-nz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taxapp-nz-hosts.yml
- group: other
  href: https://artifacts.apis.io/taxapp-nz/vendors/taxapp-nz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taxapp-nz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/taxapp-nz/security/taxapp-nz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxapp-nz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taxapp.nz/
- group: docs
  title: ''
  type: Documentation
  url: https://taxapp.nz/guides/xero/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taxapp.nz/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taxapp.nz/terms/
- group: start
  title: ''
  type: SignUp
  url: https://app.taxapp.nz/signup
- group: auth
  title: ''
  type: Security
  url: https://taxapp.nz/security/
coverage:
  checked: '2026-11-25'
  detail: All attempts to fetch OpenAPI, Swagger, or GraphQL specs from the API host returned 403, and no machine‑readable contract was found on the documentation site.
  evidence:
  - status: 403
    url: https://api.taxapp.nz/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Tax App provides New Zealand individuals and businesses with a platform to track income, expenses, and tax obligations. The service stores personal and financial data securely, offering integrations such as Xero and Google sign‑in, and complies with the New Zealand Privacy Act 2020. Users can manage records, generate reports, and export data for tax filing, while the company outlines clear data retention policies and user rights on its privacy and terms pages.
image: https://taxapp.nz/og/og-image-v2.png
layout: provider
modified: '2026-11-25'
name: Tax App
nav: Providers
network: true
overview: 'Tax App is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Tax, New Zealand, Software-as-a-Service, and Accounting.


  Tax App''s developer surface includes documentation, signup flow, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tax App Domain Security
  slug: taxapp-nz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taxapp-nz
tags:
- Finance
- Tax
- New Zealand
- Software-as-a-Service
- Accounting
website: https://taxapp.nz/
---
