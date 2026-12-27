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
- group: design
  href: https://artifacts.apis.io/plata/conformance/plata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plata-conformance.yml
- group: other
  href: https://artifacts.apis.io/plata/hosts/plata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plata-hosts.yml
- group: other
  href: https://artifacts.apis.io/plata/vendors/plata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plata-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prime.bancoplata.mx/file-service/static/eula/terms.pdf
- group: auth
  title: ''
  type: Security
  url: https://bancoplata.mx/es/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bancoplata.mx/es/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://bancoplata.mx/es/empresa/guides
- group: auth
  href: https://artifacts.apis.io/plata/security/plata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bancoplata.mx
coverage:
  checked: '2026-12-17'
  detail: The main site returns HTML shells and blocks access to OpenAPI files, providing no machine‑readable spec.
  evidence:
  - status: 403
    url: https://bancoplata.mx/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Banco Plata is a Mexican multiple banking institution offering credit cards, savings accounts, and investment products. The online portal allows customers to apply for credit cards, manage accounts, and access financial services through a mobile app. It provides detailed information on terms, privacy, security, and contact options, reflecting its role in the Mexican financial sector.
image: https://bancoplata.mx/images/v2/origination-client-web/card/social%20preview/v2/credito-cover-es.webp
layout: provider
modified: '2026-12-17'
name: Banco Plata
nav: Providers
network: true
overview: 'Banco Plata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Financial Services, Credit Cards, Savings, and Investment.


  Banco Plata''s developer surface includes documentation and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Banco Plata Domain Security
  slug: plata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plata
tags:
- Banking
- Financial Services
- Credit Cards
- Savings
- Investment
- Fintech
- Payments
website: https://bancoplata.mx
---
