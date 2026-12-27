---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/vestris/security/vestris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vestris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vestris.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://vestris.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://vestris.ai/sign-in
- group: company
  title: ''
  type: About
  url: https://vestris.ai/vision
created: '2026-07-17'
description: Vestris is an AI-powered platform that automates the real estate pre-closing process for mortgage title and closing operations. It uses browser agents to log into county tax portals, extract property records, parse purchase contracts, run tax calculations, generate title abstracts, and produce title commitments and closing documents. Positioned as "the AI processing unit for mortgage title and closing," Vestris aims to replace manual title searchers and accelerate property deal closing. The company is a Y Combinator (Summer 2026) startup based in San Francisco. As of this profile it operates a product application (waitlist / demo access) with no publicly documented developer API, developer portal, SDKs, or webhook surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vestris.png
layout: provider
modified: '2026-07-21'
name: Vestris
nav: Providers
network: true
overview: 'Vestris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Title Insurance, and Mortgage.


  Vestris'' developer surface includes pricing and 4 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.9
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vestris/vestris-2026-09-02T165823.png
security:
- kind: domain-security
  name: Vestris Domain Security
  slug: vestris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vestris
tags:
- Company
- Real Estate
- PropTech
- Title Insurance
- Mortgage
- Closing
- AI Agents
- Automation
- Document Processing
website: https://vestris.ai/
---
