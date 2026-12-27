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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for NL Tax Calculator, providing endpoints for tax estimation tools.
  name: NL Tax Calculator API
  slug: nl-tax-calculator-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nltaxcalculator-nl/llms/nltaxcalculator-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nltaxcalculator-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/nltaxcalculator-nl/well-known/nltaxcalculator-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nltaxcalculator-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/nltaxcalculator-nl/hosts/nltaxcalculator-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nltaxcalculator-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/nltaxcalculator-nl/vendors/nltaxcalculator-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nltaxcalculator-nl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nltaxcalculator-nl/security/nltaxcalculator-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nltaxcalculator-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nltaxcalculator.nl/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nltaxcalculator.nl/dutch-tax
- group: docs
  title: ''
  type: Documentation
  url: https://nltaxcalculator.nl/dutch-tax/guide
- group: docs
  title: ''
  type: APIReference
  url: https://nltaxcalculator.nl/dutch-tax/api
- group: start
  title: ''
  type: GettingStarted
  url: https://nltaxcalculator.nl/dutch-tax
- group: operate
  title: ''
  type: Support
  url: https://nltaxcalculator.nl/dutch-tax/contact
- group: company
  title: ''
  type: Blog
  url: https://nltaxcalculator.nl/dutch-tax/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nltaxcalculator.nl/dutch-tax/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nltaxcalculator.nl/dutch-tax/privacy
coverage:
  checked: '2026-11-19'
  detail: API reference page redirects but provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 301
    url: https://nltaxcalculator.nl/dutch-tax/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NL Tax Calculator provides a free online tool for estimating Dutch Box 1 (income tax) and Box 3 (wealth tax) liabilities. It supports the 2026 tax rates, includes the 30% ruling, and offers AI‑assisted explanations. The service is aimed at residents and expats in the Netherlands, requiring no sign‑up. It also offers guides, calculators, and a privacy policy compliant with GDPR.
image: https://nltaxcalculator.nl/og-image.png
layout: provider
modified: '2026-11-19'
name: NL Tax Calculator
nav: Providers
network: true
overview: 'NL Tax Calculator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tax, Netherlands, Calculator, and Finance.


  NL Tax Calculator''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 40.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NL Tax Calculator Domain Security
  slug: nltaxcalculator-nl-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nltaxcalculator-nl
tags:
- Tax
- Netherlands
- Calculator
- Finance
website: https://nltaxcalculator.nl/
---
