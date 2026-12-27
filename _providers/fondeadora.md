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
api_count: 1
apis:
- description: Public API reference not found; documentation appears absent or inaccessible.
  name: Fondeadora API
  slug: fondeadora-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fondeadora/llms/fondeadora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fondeadora-llms.txt
- group: auth
  href: https://artifacts.apis.io/fondeadora/well-known/fondeadora-ayuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fondeadora-ayuda-security.txt
- group: agent
  href: https://artifacts.apis.io/fondeadora/well-known/fondeadora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fondeadora-well-known.yml
- group: other
  href: https://artifacts.apis.io/fondeadora/hosts/fondeadora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fondeadora-hosts.yml
- group: other
  href: https://artifacts.apis.io/fondeadora/vendors/fondeadora-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fondeadora-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fondeadora
- group: auth
  href: https://artifacts.apis.io/fondeadora/security/fondeadora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fondeadora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fondeadora.com/
- group: company
  title: ''
  type: Blog
  url: https://fondeadora.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://ayuda.fondeadora.com/es/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://f4b-images-production.s3.amazonaws.com/terminos_y_condiciones_Fondeadora.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fondea-landing-assets.s3.us-east-1.amazonaws.com/Aviso+de+Privacidad+Integral_Fondea+Technologies%2C+S.A.+de+C.V.%2C+S.F.P._23112026.pdf
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable spec found on any discovered host.
  evidence:
  - status: 0
    url: https://api.fondeadora.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Fondeadora is a Mexican financial platform offering personal, professional, and business accounts. It provides digital banking services such as savings accounts, credit lines, expense management, invoice advances, and investment options. The company is regulated by Mexican financial authorities and aims to empower individuals and enterprises with accessible financial tools.
image: https://www.fondeadora.com/wp-content/uploads/2025/09/webclip.png
layout: provider
modified: '2026-12-16'
name: Fondeadora
nav: Providers
network: true
overview: 'Fondeadora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Mexico, and Digital Payments.


  Fondeadora''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.4
      score: 11.7
      weight: 0.15
    base: 14.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fondeadora Domain Security
  slug: fondeadora-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fondeadora
tags:
- Company
- Fintech
- Banking
- Mexico
- Digital Payments
website: https://fondeadora.com/
---
