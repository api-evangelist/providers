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
  type: Blog
  url: https://www.exeloncorp.com/newsroom
- group: auth
  href: https://artifacts.apis.io/exelon/security/exelon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exelon-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exelon
- group: company
  title: ''
  type: Website
  url: https://www.exeloncorp.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.exeloncorp.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.exeloncorp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exeloncorp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exeloncorp.com/terms-of-use
- group: other
  href: https://artifacts.apis.io/exelon/privacy/exelon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exelon-privacy-policy.yml
created: '2026-03-21'
description: 'Exelon Corporation is one of the largest energy delivery companies in the United States, serving more than 10 million customers through its regulated electric and gas utility subsidiaries: Atlantic City Electric, BGE, ComEd, Delmarva Power, PECO, and Pepco. Headquartered in Chicago, Illinois, Exelon operates across multiple U.S. states. No public consumer-facing developer APIs have been identified for Exelon; customer self-service is conducted through utility portals.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exelon.png
layout: provider
modified: '2026-10-06'
name: Exelon
nav: Providers
network: true
overview: 'Exelon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utility, Electric, Gas, and Fortune 500.


  Exelon''s developer surface includes engineering blog and 8 more developer resources.'
press:
- date: ''
  title: Exelon Uses Synthetic Data Generation of Grid ...
  url: https://resources.nvidia.com/en-us-energy-utilities/exelon-uses-syntheti
- date: ''
  title: Exelon's data-center demand grows 12% in third quarter, ...
  url: https://www.reuters.com/business/energy/exelon-beats-quarterly-profit-estimates-higher-electricity-rates-2025-11-04/
- date: ''
  title: President and CEO of Exelon Calvin Butler joined Bret Baier ...
  url: https://www.instagram.com/reel/DWHB6gfgGYQ/
- date: ''
  title: What AI-Driven Data Centers Mean for Energy Demands
  url: https://www.exeloncorp.com/grid/what-ai-driven-data-centers-mean-for-energy-demands
- date: ''
  title: Co-location
  url: https://www.exeloncorp.com/policy-and-issues/Co-location
random_paper: 11
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exelon/exelon-2026-06-20T180929.png
security:
- kind: domain-security
  name: Exelon Domain Security
  slug: exelon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exelon
tags:
- Energy
- Utility
- Electric
- Gas
- Fortune 500
website: https://www.exeloncorp.com
---
