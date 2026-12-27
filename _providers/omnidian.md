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
- group: auth
  href: https://artifacts.apis.io/omnidian/security/omnidian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnidian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omnidian.com/
- group: company
  title: ''
  type: Blog
  url: https://www.omnidian.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.omnidian.com/commercial-client-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.omnidian.com/HelpCenter/s/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omnidian.com/msa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.omnidian.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omnidian
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/omnidian_stock/
- group: agent
  href: https://artifacts.apis.io/omnidian/llms/omnidian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omnidian-llms.txt
- group: other
  href: https://artifacts.apis.io/omnidian/privacy/omnidian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omnidian-privacy-policy.yml
coverage:
  checked: '2026-08-04'
  detail: Omnidian's production API gateway at api.service.omnidian.com (CNAME api-gateway-kube.service.omnidian.com) rejects every anonymous request with HTTP 401 — including /openapi.json, /graphql and every /.well-known/* path — and the only reachable human surfaces are the Client Portal SPA and a Salesforce Field Service Partner Portal login, while the marketing site's full page sitemap contains no developer, API or documentation page at all.
  evidence:
  - status: 401
    url: https://api.service.omnidian.com/openapi.json
  - status: 401
    url: https://api.service.omnidian.com/graphql
  - status: 404
    url: https://www.omnidian.com/.well-known/api-catalog
  - status: 200
    url: https://omnidian.my.site.com/OmnidianFieldServicePartnerPortal/s/
  reason: partner-login
  state: gated
created: '2026-08-04'
description: Omnidian, Inc. is a Seattle-based clean energy performance assurance company, founded in 2015, that protects and accelerates investments in residential and commercial solar and battery storage. Its proprietary, machine-learning driven software platform continuously monitors distributed solar assets, diagnoses hardware, communication and environmental faults such as soiling, shading and snow, dispatches a nationwide field service technician network across 48 states, Washington D.C. and Puerto Rico, and underwrites a 95% energy production guarantee that reimburses owners for covered shortfalls. Omnidian serves installers, EPCs, developers, IPPs, solar financing providers, commercial real estate owners and asset investors, and is a Certified B Corporation and a member of the SunSpec Alliance. Its monitoring platform, client portal and field service partner portal are operated as private, authenticated systems; Omnidian publishes no public developer program, API documentation, or
  machine-readable API contract.
image: https://www.omnidian.com/wp-content/uploads/2023/12/logo3x.png
layout: provider
modified: '2026-08-04'
name: Omnidian
nav: Providers
network: true
overview: 'Omnidian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Solar, Clean Energy, and Renewable Energy.


  Omnidian''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnidian/omnidian-2026-08-07T190149.png
security:
- kind: domain-security
  name: Omnidian Domain Security
  slug: omnidian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: omnidian
tags:
- Company
- Energy
- Solar
- Clean Energy
- Renewable Energy
- Asset Management
- Monitoring
- Performance Assurance
- Battery Storage
- Field Service Management
website: https://www.omnidian.com/
---
