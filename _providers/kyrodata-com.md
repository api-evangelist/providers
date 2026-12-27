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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/kyrodata-com/plans/kyrodata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kyrodata-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kyrodata.com/pt-BR/trust
- group: design
  href: https://artifacts.apis.io/kyrodata-com/conformance/kyrodata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kyrodata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kyrodata-com/llms/kyrodata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kyrodata-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/kyrodata-com/well-known/kyrodata-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kyrodata-com-security.txt
- group: auth
  href: https://artifacts.apis.io/kyrodata-com/well-known/kyrodata-com-kyrodata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kyrodata-com-kyrodata-security.txt
- group: agent
  href: https://artifacts.apis.io/kyrodata-com/well-known/kyrodata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kyrodata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kyrodata-com/hosts/kyrodata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kyrodata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kyrodata-com/vendors/kyrodata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kyrodata-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.kyrodata.com/es/trust
- group: company
  title: ''
  type: Newsroom
  url: https://www.kyrodata.com/es/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kyrodata
- group: auth
  href: https://artifacts.apis.io/kyrodata-com/security/kyrodata-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kyrodata-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kyrodata-com/security/kyrodata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyrodata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kyrodata.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kyrodata.com/pt-BR/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.kyrodata.com/pt-BR/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.kyrodata.com/pt-BR/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kyrodata.com/pt-BR/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.kyrodata.com/pt-BR/support
- group: company
  title: ''
  type: Blog
  url: https://www.kyrodata.com/pt-BR/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kyrodata.com/pt-BR/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kyrodata.com/pt-BR/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kyrodata.com/pt-BR/privacy-policy
created: '2026-11-14'
description: Kyrodata provides Brazilian commodity price forecasts and trade data intelligence. The platform offers searchable, auditable data from official sources, covering imports, exports, NCM codes, and market trends. Users can access historical series, forecasts, and detailed analytics for commodities like corn and soybeans, with transparent methodology and source links.
image: https://www.kyrodata.com/og/home-1200x630.jpg
layout: provider
modified: '2026-11-14'
name: Kyrodata
nav: Providers
network: true
overview: 'Kyrodata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Commodities, Forecasting, Trade Intelligence, and Brazil.


  Kyrodata''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Kyrodata Plans Pricing
  plan_count: 3
  slug: kyrodata-com-plans-pricing
random_paper: 27
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 31.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 33.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyrodata-com/kyrodata-com-2026-12-08T223719.png
security:
- kind: domain-security
  name: Kyrodata Domain Security
  slug: kyrodata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Kyrodata Vulnerability Disclosure
  slug: kyrodata-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kyrodata-com
tags:
- Data
- Commodities
- Forecasting
- Trade Intelligence
- Brazil
website: https://kyrodata.com/
---
