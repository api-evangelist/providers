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
  href: https://artifacts.apis.io/analytichem/security/analytichem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/analytichem-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.analytichem.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.analytichem.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.analytichem.com
- group: docs
  title: ''
  type: ProductDocumentation
  url: https://www.analytichem.com/product-documentation
created: '2026-07-17'
description: AnalytiChem is a global manufacturer of laboratory supplies, producing certified reference materials, specialized laboratory consumables, and sample-preparation systems for life sciences, environmental, materials, and lab-essentials markets. Its product families span ready-to-use culture media for microbial monitoring in pharmaceutical, food, beverage and environmental testing; laboratory standards for measuring heavy metals, pesticides and other contaminants; reference materials for the petrochemical, mining, metals and EV-battery industries; and reagents and solvents for chemical work and sample analysis. The company operates under ISO 17034, ISO 17025 and ISO 9001 quality accreditations. It was surfaced as a portfolio company of Battery Ventures and added to the API Evangelist network. As of this enrichment pass AnalytiChem publishes no public API, developer portal, or machine-readable specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/analytichem.png
layout: provider
modified: '2026-10-06'
name: AnalytiChem
nav: Providers
network: true
overview: 'AnalytiChem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chemicals, Laboratory, Reference Materials, and Life Sciences.


  AnalytiChem''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/analytichem/analytichem-2026-07-25T200151.png
security:
- kind: domain-security
  name: AnalytiChem Domain Security
  slug: analytichem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: analytichem
tags:
- Company
- Chemicals
- Laboratory
- Reference Materials
- Life Sciences
- Environmental Testing
- Materials Science
- Culture Media
- Reagents
- Analytical Chemistry
website: https://www.analytichem.com
---
