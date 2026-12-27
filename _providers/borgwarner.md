---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/borgwarner/security/borgwarner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/borgwarner-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/borgwarner
- group: company
  title: ''
  type: Website
  url: https://www.borgwarner.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.borgwarner.com/investors
- group: company
  title: ''
  type: Newsroom
  url: https://www.borgwarner.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.borgwarner.com/careers
- group: other
  title: ''
  type: Sustainability
  url: https://www.borgwarner.com/sustainability
- group: company
  title: ''
  type: Blog
  url: https://www.borgwarner.com/newsroom/press-releases
- group: agent
  href: https://artifacts.apis.io/borgwarner/well-known/borgwarner-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/borgwarner-well-known.yml
- group: design
  href: https://artifacts.apis.io/borgwarner/conformance/borgwarner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/borgwarner-conformance.yml
- group: auth
  href: https://artifacts.apis.io/borgwarner/authentication/borgwarner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/borgwarner-authentication.yml
- group: agent
  href: https://artifacts.apis.io/borgwarner/llms/borgwarner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/borgwarner-llms.txt
- group: build
  href: https://artifacts.apis.io/borgwarner/packages/borgwarner-packages.yml
  title: ''
  type: Packages
  url: packages/borgwarner-packages.yml
- group: commercial
  href: https://artifacts.apis.io/borgwarner/plans/borgwarner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/borgwarner-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/borgwarner/rate-limits/borgwarner-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/borgwarner-rate-limits.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.borgwarner.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.borgwarner.com/docs/default-source/legal-documents/us-privacy-policy.pdf
- group: commercial
  href: https://artifacts.apis.io/borgwarner/terms/borgwarner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/borgwarner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/borgwarner/privacy/borgwarner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/borgwarner-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/borgwarner/eligibility/borgwarner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/borgwarner-eligibility.yml
coverage:
  checked: '2026-09-04'
  detail: BorgWarner sells propulsion hardware to vehicle OEMs under negotiated supply programs and machine-to-machine integration runs over supplier EDI (X12/EDIFACT), not HTTP — api., developer. and docs.borgwarner.com do not resolve, and the only API-shaped surface on the domain is the Sitefinity CMS OData v4 service at /api/default, which 401s to anonymous callers.
  evidence:
  - status: 401
    url: https://www.borgwarner.com/api/default/$metadata
  - status: 404
    url: https://www.borgwarner.com/openapi.json
  - status: 200
    url: https://www.borgwarner.com/.well-known/oauth-authorization-server
  - status: 404
    url: https://api.github.com/orgs/borgwarner
  reason: not-a-software-company
  state: none
created: '2026-03-21'
description: BorgWarner is a global automotive supplier designing and manufacturing propulsion systems, thermal management, battery systems, charging solutions, and power electronics for combustion, hybrid, and electric vehicles. The company accelerates the world's transition to clean, efficient mobility across passenger and commercial vehicle markets.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/borgwarner.png
layout: provider
modified: '2026-09-04'
name: BorgWarner
nav: Providers
network: true
overview: 'BorgWarner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Connected Vehicles, Clean Mobility, Electric Vehicles, and Propulsion Systems.


  BorgWarner''s developer surface includes engineering blog, authentication, and 18 more developer resources.'
plans:
- name: BorgWarner Plans Pricing
  plan_count: 0
  slug: borgwarner-plans-pricing
press:
- date: ''
  title: BorgWarner Partners with Manufacture 2030 to Reduce ...
  url: https://www.borgwarner.com/newsroom/press-releases/2024/03/06/borgwarner-partners-with-manufacture-2030-to-reduce-supply-chain-emissions
- date: ''
  title: We're excited to introduce our all new Turbine Generator ...
  url: https://www.instagram.com/p/DUoA8sFkgPc/
- date: ''
  title: BorgWarner Reports 2025 Results and Provides 2026 ...
  url: https://www.borgwarner.com/newsroom/press-releases/2026/02/11/borgwarner-reports-2025-results-and-provides-2026-guidance--returned-approximately--630-million-to-shareholders-in-2025--strategically-enters-data-center-market-with-turbine-generator-system-award
- date: ''
  title: BorgWarner Strategically Enters Data Center Market with ...
  url: https://www.prnewswire.com/news-releases/borgwarner-strategically-enters-data-center-market-with-power-generation-solution-award-302684780.html
- date: ''
  title: BorgWarner Strategically Enters Data Center Market with ...
  url: https://www.borgwarner.com/newsroom/press-releases/2026/02/11/borgwarner-strategically-enters-data-center-market-with-power-generation-solution-award
random_paper: 1
rate_limits:
- limit_count: 0
  name: BorgWarner Rate Limits
  slug: borgwarner-rate-limits
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 16.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 17.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/borgwarner/borgwarner-2026-06-20T173610.png
security:
- kind: authentication
  name: BorgWarner Authentication
  slug: borgwarner-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: BorgWarner Domain Security
  slug: borgwarner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: borgwarner
tags:
- Automotive
- Connected Vehicles
- Clean Mobility
- Electric Vehicles
- Propulsion Systems
- Fortune 500
website: https://www.borgwarner.com
---
