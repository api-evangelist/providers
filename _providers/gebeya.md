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
- group: company
  title: ''
  type: Website
  url: https://www.gebeya.com/
- group: company
  title: ''
  type: Blog
  url: https://gebeya.com/blog
- group: operate
  title: ''
  type: Support
  url: https://gebeya.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gebeya.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gebeya.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Gebeya
- group: other
  title: Dala Studio
  type: Product
  url: https://dala.gebeya.com/
- group: other
  title: Jitume
  type: Product
  url: https://jitume.gebeya.com/
- group: auth
  href: https://artifacts.apis.io/gebeya/security/gebeya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gebeya-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gebeya/llms/gebeya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gebeya-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gebeya/terms/gebeya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gebeya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gebeya/privacy/gebeya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gebeya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gebeya/eligibility/gebeya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gebeya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gebeya/ai-preferences/gebeya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gebeya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gebeya/data-license/gebeya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gebeya-data-license.yml
created: '2026-07-17'
description: Gebeya is an Ethiopian talent-cloud and marketplace technology company headquartered in Addis Ababa, founded in 2016 by Amadou Daffe and Hiruy Amanuel. It trains, vets, and connects African tech talent with organizations, and provides a Marketplace-as-a-Service platform (Gebeya-Jenga) that lets entrepreneurs launch branded, multi-tenant service marketplaces with built-in payments and analytics. Its current products include Dala Studio and Jitume, applying LLMs and proprietary data to build AI agents and workforce-intelligence tools for the African digital economy. Gebeya is backed by Partech. As of this profiling it publishes no public developer API, OpenAPI specification, or SDK.
image: https://gebeya.com/wp-content/uploads/2024/02/cropped-gebeyalogo-192x192.png
layout: provider
modified: '2026-07-19'
name: Gebeya
nav: Providers
network: true
overview: 'Gebeya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Talent, Africa, and Software-as-a-Service.


  Gebeya''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ethiopia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gebeya/gebeya-2026-07-25T215518.png
security:
- kind: domain-security
  name: Gebeya Domain Security
  slug: gebeya-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gebeya
tags:
- Company
- Marketplace
- Talent
- Africa
- Software-as-a-Service
- Marketplace as a Service
- Artificial Intelligence
- Ethiopia
website: https://www.gebeya.com/
---
