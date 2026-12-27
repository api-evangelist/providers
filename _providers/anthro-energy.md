---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/anthro-energy/security/anthro-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anthro-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anthroenergy.com
- group: company
  title: ''
  type: Blog
  url: https://www.anthroenergy.com/news-updates/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anthroenergy.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anthroenergy.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.anthroenergy.com/contact/
- group: agent
  href: https://artifacts.apis.io/anthro-energy/llms/anthro-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anthro-energy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/anthro-energy/terms/anthro-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anthro-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anthro-energy/privacy/anthro-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anthro-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anthro-energy/eligibility/anthro-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anthro-energy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anthro-energy/ai-preferences/anthro-energy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anthro-energy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anthro-energy/data-license/anthro-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anthro-energy-data-license.yml
created: '2026-07-17'
description: Anthro Energy is a battery materials company based in Alameda, California, developing next-generation electrolyte technology for lithium-ion and next-gen battery cells. Its flagship Proteus platform is a drop-in electrolyte that increases energy density, improves safety, and adds mechanical integrity without requiring changes to existing gigafactory manufacturing infrastructure, and is compatible with a wide range of anodes, separators, and cathodes. Spun out of research at Stanford, Anthro Energy is a portfolio company of Union Square Ventures and Ultratech Capital. It is a physical-materials company with no public API surface; this profile is maintained in the API Evangelist network for company and market discovery.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anthro-energy.png
layout: provider
modified: '2026-07-17'
name: Anthro Energy
nav: Providers
network: true
overview: 'Anthro Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Batteries, Electrolyte, and Materials Science.


  Anthro Energy''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 12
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anthro-energy/anthro-energy-2026-07-25T200408.png
security:
- kind: domain-security
  name: Anthro Energy Domain Security
  slug: anthro-energy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anthro-energy
tags:
- Company
- Energy
- Batteries
- Electrolyte
- Materials Science
- Clean Energy
- Manufacturing
website: https://www.anthroenergy.com
---
