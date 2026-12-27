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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/volter/security/volter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getvolter.com
- group: agent
  href: https://artifacts.apis.io/volter/well-known/volter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/volter-well-known.yml
- group: agent
  href: https://artifacts.apis.io/volter/llms/volter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volter-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://volter-marketing-site.s3.eu-west-2.amazonaws.com/get_volter_ltd_privacy_policy.pdf
- group: operate
  title: ''
  type: Support
  url: https://getvolter.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.getvolter.com/
- group: other
  href: https://artifacts.apis.io/volter/privacy/volter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/volter-privacy-policy.yml
created: '2026-07-17'
description: Volter (Get Volter Ltd) is a London-based energy platform that connects UK businesses with renewable generators to procure cheaper, greener electricity, and helps commercial real estate owners and generators deploy, optimize, and monetize rooftop solar and other onsite renewable assets. The platform spans renewable energy matching, solar optimization, and a forthcoming energy management suite with analytics, anomaly detection, flexible asset control, and battery storage. Backed by Transition and Seedcamp with a $3.2M pre-seed round in 2024. Volter does not currently publish a public API or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/volter.png
layout: provider
modified: '2026-07-21'
name: Volter
nav: Providers
network: true
overview: 'Volter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Renewable Energy, Solar, and Energy Management.


  Volter''s developer surface includes support and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 11.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/volter/volter-2026-09-02T170222.png
security:
- kind: domain-security
  name: Volter Domain Security
  slug: volter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: volter
tags:
- Company
- Energy
- Renewable Energy
- Solar
- Energy Management
- Real Estate
- Sustainability
website: https://getvolter.com
---
