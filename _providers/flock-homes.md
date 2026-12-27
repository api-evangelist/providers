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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://flockhomes.com/stories
- group: auth
  href: https://artifacts.apis.io/flock-homes/security/flock-homes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flock-homes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flockhomes.com
- group: start
  title: ''
  type: SignUp
  url: https://www.flockhomes.com/onboarding
- group: start
  title: ''
  type: Login
  url: https://investor.flockhomes.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flockhomes.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flockhomes.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/flock-homes/terms/flock-homes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flock-homes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flock-homes/privacy/flock-homes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flock-homes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flock-homes/eligibility/flock-homes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flock-homes-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flock-homes/data-license/flock-homes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flock-homes-data-license.yml
created: '2026-07-17'
description: Flock Homes is a real estate investment platform, founded in 2020 and backed by a16z, that lets individual rental-property owners retire from active landlording by contributing their single-family and multifamily homes into a professionally managed, diversified residential real estate fund. Flock uses a 721 Exchange (an UPREIT contribution) so owners can trade appreciated rental property for fund shares on a tax-deferred basis, deferring capital gains and depreciation-recapture taxes while eliminating repair, vacancy, and eviction responsibilities. Fund investors receive quarterly cash-flow distributions and long-term appreciation across a nationwide portfolio, with Flock handling all property management, maintenance, and tenant operations. No public developer API, SDK, or documentation surface has been found; this profile is maintained as a company record in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flock-homes.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.flockhomes.com over HTTP.
  name: Flock Homes MCP Server
  slug: flock-homes
modified: '2026-10-06'
name: Flock Homes
nav: Providers
network: true
overview: 'Flock Homes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Investment, Property Management, and 721 Exchange.


  Flock Homes'' developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flock-homes/flock-homes-2026-07-25T214811.png
security:
- kind: domain-security
  name: Flock Homes Domain Security
  slug: flock-homes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flock-homes
tags:
- Company
- Real Estate
- Investment
- Property Management
- 721 Exchange
- Fund
- PropTech
- Fintech
website: https://www.flockhomes.com
---
