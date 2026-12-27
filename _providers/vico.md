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
    mcp_server: verified
    mcp_tool_quality: quarter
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
  score: 9.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://getvico.com
- group: company
  title: ''
  type: About
  url: https://getvico.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://getvico.com/blog
- group: operate
  title: ''
  type: Support
  url: https://getvico.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getvico.com/terminos-y-condiciones/latest
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getvico.com/terminos-y-condiciones/latest
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vicorooms/
- group: auth
  href: https://artifacts.apis.io/vico/security/vico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vico-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vico/terms/vico-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vico-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vico/privacy/vico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vico-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vico/eligibility/vico-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vico-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vico/data-license/vico-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vico-data-license.yml
created: '2026-07-17'
description: Vico (getvico.com) is a Colombian marketplace for finding and renting furnished rooms, aparta-estudios, and apartments for shared, medium- to long-term stays across cities such as Bogotá and Medellín. Guests browse and book verified co-living spaces while hosts list and manage rooms, under the tagline "Ama donde vives" (Love where you live). It is a consumer-facing accommodation platform backed by 500 Global; it exposes no public developer API program, OpenAPI, GraphQL, or /.well-known discovery surface as of this enrichment pass.
image: https://api.getvico.com/images/opengraph/facebook_opengraph_vicorooms.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.getvico.com over HTTP; 2 tools listed.
  name: Vico MCP Server
  slug: vico
modified: '2026-07-21'
name: Vico
nav: Providers
network: true
overview: 'Vico is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Rentals, Housing, and Marketplace.


  Vico''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vico/vico-2026-09-02T165846.png
security:
- kind: domain-security
  name: Vico Domain Security
  slug: vico-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vico
tags:
- Company
- Real Estate
- Rentals
- Housing
- Marketplace
- Co-Living
- Colombia
- Travel
website: https://getvico.com
---
