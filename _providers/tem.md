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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Private platform API powering the Tem RED utility application. Served from an AWS API Gateway at api.tem.energy and gated behind OIDC authentication; no public OpenAPI, SDK, or developer documentation
  name: Tem RED Platform API
  slug: tem-red-platform-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.tem.energy/blog
- group: auth
  href: https://artifacts.apis.io/tem/security/tem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tem.energy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tem.energy
- group: operate
  title: ''
  type: Support
  url: https://tem.energy/get-in-touch
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tem.energy/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tem.energy/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tem-energy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tem-energy/
- group: commercial
  href: https://artifacts.apis.io/tem/terms/tem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tem/privacy/tem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tem/eligibility/tem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tem-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tem/ai-preferences/tem-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tem-ai-preferences.yml
created: '2026-07-17'
description: Tem (Tem-Energy Limited) is a UK-based energy technology company building AI-native transaction infrastructure for a modern energy market. Its RED platform is a modern utility that removes wholesale market markups to cut business electricity costs by up to 30%, provides transparent line-by-line billing from half-hourly meter data, and gives generators fairer earnings with renewable-energy traceability across 6,000+ sites. Backed by a February 2026 GBP 55M Series B led by Lightspeed Venture Partners. The customer-facing platform runs at app.tem.energy behind an OIDC login; the platform API at api.tem.energy is a private AWS API Gateway with no publicly documented developer surface at the time of profiling.
image: https://app.tem.energy/assets/images/tem-symbol-orange.png
layout: provider
modified: '2026-10-06'
name: Tem
nav: Providers
network: true
overview: 'Tem is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity, Utilities, and Sustainability.


  Tem''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 17.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.87
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tem/tem-2026-10-11T130744.png
security:
- kind: domain-security
  name: Tem Domain Security
  slug: tem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tem
tags:
- Company
- Energy
- Electricity
- Utilities
- Sustainability
- Renewable Energy
- Fintech
- Infrastructure
- United Kingdom
website: https://tem.energy
---
