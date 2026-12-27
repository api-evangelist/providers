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
  type: BlogRSS
  url: https://biomemakers.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://biomemakers.com
- group: start
  title: ''
  type: Portal
  url: https://portal.becrop.com/login
- group: start
  title: ''
  type: Login
  url: https://portal.becrop.com/login
- group: operate
  title: ''
  type: Support
  url: https://info.biomemakers.com/support
- group: company
  title: ''
  type: Blog
  url: https://biomemakers.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/biomemakers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biomemakers.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biomemakers.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/biome-makers/security/biome-makers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biome-makers-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/biome-makers/llms/biome-makers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biome-makers-llms.txt
- group: commercial
  href: https://artifacts.apis.io/biome-makers/terms/biome-makers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biome-makers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biome-makers/privacy/biome-makers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biome-makers-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biome-makers/eligibility/biome-makers-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biome-makers-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/biome-makers/data-license/biome-makers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biome-makers-data-license.yml
created: '2026-07-17'
description: Biome Makers is a global agricultural technology company founded in 2015 and headquartered in El Macero, California, that uses soil microbiome DNA sequencing and machine learning to measure and restore soil health. Its BeCrop platform decodes the functionality of soil microbial communities across 200+ crops in 56+ countries, delivering agronomic recommendations, agricultural-input validation, and supply-chain sustainability benchmarking to farmers, ag retailers, CPG companies, and research labs. Products include BeCrop Farm, BeCrop Test, BeCrop Trials, and BeCrop Rate. BeCrop is accessible via API for large-scale partner integrations, though the developer API is partner-gated and no public OpenAPI specification is currently published.
image: https://biomemakers.com/hubfs/Web%20Images/Logos/Logo%20BMK%20Horizontal%20Light-1.svg
layout: provider
modified: '2026-10-06'
name: Biome Makers
nav: Providers
network: true
overview: 'Biome Makers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AgTech, Soil Health, Soil Microbiome, and Agriculture.


  Biome Makers'' developer surface includes developer portal, support, engineering blog, and 12 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 17.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.92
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biome-makers/biome-makers-2026-07-25T203047.png
security:
- kind: domain-security
  name: Biome Makers Domain Security
  slug: biome-makers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biome-makers
tags:
- Company
- AgTech
- Soil Health
- Soil Microbiome
- Agriculture
- DNA Sequencing
- Machine Learning
- Sustainability
website: https://biomemakers.com
---
