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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/banco-galicia/llms/banco-galicia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banco-galicia-llms.txt
- group: agent
  href: https://artifacts.apis.io/banco-galicia/well-known/banco-galicia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banco-galicia-well-known.yml
- group: other
  href: https://artifacts.apis.io/banco-galicia/hosts/banco-galicia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banco-galicia-hosts.yml
- group: other
  href: https://artifacts.apis.io/banco-galicia/vendors/banco-galicia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banco-galicia-vendors.yml
- group: auth
  href: https://artifacts.apis.io/banco-galicia/security/banco-galicia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banco-galicia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.galicia.ar/
- group: operate
  title: ''
  type: HelpCenter
  url: https://ayuda.bancogalicia.com.ar/
coverage:
  checked: '2026-11-02'
  detail: The main site https://www.galicia.ar/ serves only a JavaScript shell with no machine-readable documentation.
  evidence:
  - status: 200
    url: https://www.galicia.ar/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-02'
description: Banco Galicia is a leading Argentine bank offering a wide range of financial products and services, including personal and business accounts, credit cards, loans, mortgages, investments, and digital banking solutions. The bank’s website provides detailed information on its offerings, promotions, and customer support channels, reflecting its commitment to modern banking experiences for individuals and enterprises across Argentina.
image: https://www.galicia.ar/etc.clientlibs/galicia/clientlibs/clientlib-react/resources/logoGalicia.png
layout: provider
modified: '2026-11-02'
name: Banco Galicia
nav: Providers
network: true
overview: Banco Galicia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Finance, Argentina, and Consumer Banking.
random_paper: 34
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 20.4
      score: 8.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.7
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Banco Galicia Domain Security
  slug: banco-galicia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: banco-galicia
tags:
- Company
- Banking
- Finance
- Argentina
- Consumer Banking
website: https://www.galicia.ar/
---
