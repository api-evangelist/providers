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
  href: https://artifacts.apis.io/maymaan-research/security/maymaan-research-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maymaan-research-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maymaan.com/
- group: operate
  title: ''
  type: Support
  url: https://maymaan.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://maymaan.com/stories
- group: company
  title: ''
  type: Press
  url: https://maymaan.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maymaan.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maymaan.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maymaan-research-llc/
- group: agent
  href: https://artifacts.apis.io/maymaan-research/llms/maymaan-research-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maymaan-research-llms.txt
- group: commercial
  href: https://artifacts.apis.io/maymaan-research/terms/maymaan-research-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maymaan-research-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maymaan-research/privacy/maymaan-research-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maymaan-research-privacy-policy.yml
coverage:
  checked: '2026-08-25'
  detail: MayMaan Research manufactures water-and-bio-alcohol internal combustion engines and generator sets (the AquaStroke A35 and AV2); its entire public site is product marketing plus a quote-request form, and the apex host returns a genuine 404 for /openapi.json, /swagger.json, /api-docs, /graphql, /llms.txt and every /.well-known/ path, with a control probe confirming it is not a soft-404 catch-all.
  evidence:
  - status: 404
    url: https://maymaan.com/openapi.json
  - status: 404
    url: https://maymaan.com/graphql
  - status: 404
    url: https://maymaan.com/.well-known/agent-card.json
  - status: 404
    url: https://maymaan.com/this-path-should-not-exist-xyz123
  - status: 200
    url: https://maymaan.com/
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'MayMaan Research is a clean-energy engineering company that redesigns the internal combustion engine around its patented AquaStroke platform, a piston engine that runs on a blend of roughly 70% water and 30% bio-alcohol (ethanol or methanol) instead of gasoline or diesel. The company builds modular generator sets and powertrains that scale from a 35 kW unit (A35) through the AV2 to multi-megawatt installations, and it positions them as drop-in replacements for diesel gensets in power generation, EV charging infrastructure, data centers, telecommunications, marine, construction, agriculture, defense and off-grid deployments, with near-zero NOx, SOx, CO2 and particulate output. MayMaan is headquartered in Hollywood, Florida with a European office in Paris, holds engine and fuel-system patents internationally, and raised a $30 million Series A led by WAVE Equity Partners. It is a hardware manufacturer: as of this profile it publishes no public API, developer portal, SDK or machine-readable
  interface of any kind.'
image: https://maymaan.b-cdn.net/assets/frontend/img/footer-logo.webp
layout: provider
modified: '2026-08-25'
name: MayMaan Research
nav: Providers
network: true
overview: 'MayMaan Research is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Clean Energy, Power Generation, and Engines.


  MayMaan Research''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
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
screenshot: https://apis.io/screenshots/maymaan-research/maymaan-research-2026-09-02T150448.png
security:
- kind: domain-security
  name: MayMaan Research Domain Security
  slug: maymaan-research-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maymaan-research
tags:
- Company
- Energy
- Clean Energy
- Power Generation
- Engines
- Manufacturing
- Hardware
- Sustainability
- Data Center
- Automotive
website: https://maymaan.com/
---
