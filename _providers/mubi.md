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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mubi/security/mubi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mubi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mubi.com/
- group: operate
  title: ''
  type: Support
  url: https://help.mubi.com/
- group: company
  title: ''
  type: Blog
  url: https://mubi.com/en/notebook
- group: commercial
  title: ''
  type: Pricing
  url: https://mubi.com/en/us/memberships
- group: start
  title: ''
  type: SignUp
  url: https://mubi.com/en/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mubi.com/en/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mubi.com/en/privacy_policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mubi
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/mubi-stock
- group: commercial
  href: https://artifacts.apis.io/mubi/terms/mubi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mubi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mubi/eligibility/mubi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mubi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mubi/ai-preferences/mubi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mubi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mubi/data-license/mubi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mubi-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: MUBI ships an end-user streaming product only — developer.mubi.com and docs.mubi.com do not resolve, mubi.com/developers 404s, and no OpenAPI, GraphQL, MCP, agent card or llms.txt is served on mubi.com, api.mubi.com, help.mubi.com or feeds.mubi.com; the api.mubi.com host that backs MUBI's own web/mobile/TV clients is undocumented and answers with "CLIENT_COUNTRY HTTP HEADER is required" rather than any published contract.
  evidence:
  - status: 404
    url: https://mubi.com/developers
  - status: 404
    url: https://api.mubi.com/openapi.json
  - status: 404
    url: https://api.mubi.com/graphql
  - status: 422
    url: https://api.mubi.com/v3/films
  - status: 404
    url: https://mubi.com/.well-known/agent-card.json
  - status: 302
    url: https://mubi.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: MUBI is a London-headquartered global streaming service, film distributor and production company founded in 2007 by Efe Cakarel (originally as The Auteurs, rebranded MUBI in 2010). It operates a curated subscription video-on-demand service for arthouse, independent, documentary and world cinema across more than 190 countries, alongside MUBI GO (weekly cinema tickets), the Notebook film-criticism publication and print magazine, MUBI Editions, a merchandise shop, and theatrical distribution and sales arms including The Match Factory and Cineart. MUBI publishes no public developer program, API documentation, or machine-readable specification; the api.mubi.com host serves its own first-party web, mobile and TV clients only.
image: https://assets.mubicdn.net/splash/volver.jpg
layout: provider
modified: '2026-08-04'
name: MUBI
nav: Providers
network: true
overview: 'MUBI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Streaming, Media, Entertainment, and Film.


  MUBI''s developer surface includes support, engineering blog, pricing, signup flow, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mubi/mubi-2026-10-11T191048.png
security:
- kind: domain-security
  name: MUBI Domain Security
  slug: mubi-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: mubi
tags:
- Company
- Streaming
- Media
- Entertainment
- Film
- Video-on-Demand
- Subscription
- Distribution
website: https://mubi.com/
---
