---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: CKAN Action API for data.overheid.nl, a consistent JSON-over-HTTP interface over a catalog of 20,386 datasets. Standard actions include package_search, package_show, package_list, organization_list, g
  name: data.overheid.nl CKAN Action API
  slug: catalog
artifact_total: 6
common:
- group: operate
  title: ''
  type: Support
  url: https://data.overheid.nl/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.overheid.nl/privacy
- group: start
  title: ''
  type: Login
  url: https://data.overheid.nl/gebruiker/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/developer-overheid-nl
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.overheid.nl/
- group: auth
  href: https://artifacts.apis.io/data-overheid-nl/security/data-overheid-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/data-overheid-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/data-overheid-nl/security/data-overheid-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-overheid-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.overheid.nl/data
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ckan.org/en/latest/api/
- group: commercial
  href: https://artifacts.apis.io/data-overheid-nl/plans/data-overheid-nl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/data-overheid-nl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/data-overheid-nl/rate-limits/data-overheid-nl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/data-overheid-nl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/data-overheid-nl/finops/data-overheid-nl-finops.yml
  title: ''
  type: FinOps
  url: finops/data-overheid-nl-finops.yml
- group: other
  href: https://artifacts.apis.io/data-overheid-nl/review.yml
  title: ''
  type: Review
  url: review.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/developer-overheid-nl/skills-developer-overheid-nl
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/developer-overheid-nl/skills-standaarden
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/developer-overheid-nl/repo-docs-generator
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/developer-overheid-nl/skills-geo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/developer-overheid-nl/skills-internet
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/developer-overheid-nl/skills-monitoring-triage
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/developer-overheid-nl/skills-sbom
created: '2026-06-04'
description: data.overheid.nl is a national government open-data portal for Netherlands running CKAN. It exposes the CKAN catalog API, a standardized machine-readable interface over approximately 20,386 datasets, supporting programmatic dataset search, metadata retrieval, and resource access. Because it runs CKAN, it shares a consistent API surface with every other CKAN portal, making it uniformly harvestable and integrable.
finops:
- has_sources: true
  method: generated
  name: data.overheid.nl Finops
  primary_unit: ''
  service_category: Open Data
  slug: data-overheid-nl-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/data-overheid-nl.png
layout: provider
modified: '2026-06-04'
name: data.overheid.nl
nav: Providers
network: true
overview: 'data.overheid.nl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, CKAN, Data Catalog, DCAT, and Government Data.


  data.overheid.nl''s developer surface includes support, documentation, and 18 more developer resources.'
plans:
- name: data.overheid.nl Plans Pricing
  plan_count: 1
  slug: data-overheid-nl-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: data.overheid.nl Rate Limits
  slug: data-overheid-nl-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.06
      facet: regulatory
      mean: 13.3
      score: 20.4
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/data-overheid-nl/data-overheid-nl-2026-06-20T175606.png
security:
- kind: domain-security
  name: data.overheid.nl Domain Security
  slug: data-overheid-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: data.overheid.nl Vulnerability Disclosure
  slug: data-overheid-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: data-overheid-nl
tags:
- Open Data
- CKAN
- Data Catalog
- DCAT
- Government Data
- National Government
- Netherlands
website: https://data.overheid.nl/data
---
