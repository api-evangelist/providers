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
api_count: 1
apis:
- description: API for Bertis services (no public spec found)
  name: Bertis API
  slug: bertis-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bertis/hosts/bertis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bertis-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.bertis.com/bbs/register.php
- group: auth
  href: https://artifacts.apis.io/bertis/security/bertis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bertis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bertis.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-09-27'
description: Bertis is a South Korean biotechnology company specializing in AI-driven proteomics solutions for precision medicine. It offers integrated platforms for protein analysis, early cancer detection biomarkers, and collaborative research services, aiming to accelerate drug development and personalized healthcare.
image: https://www.bertis.com/img/og_images.jpg
layout: provider
modified: '2026-09-27'
name: Bertis
nav: Providers
network: true
overview: 'Bertis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Proteomics, Precision Medicine, Artificial Intelligence, and South Korea.


  Bertis'' developer surface includes signup flow and 3 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 7.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bertis/bertis-2026-10-11T101928.png
security:
- kind: domain-security
  name: Bertis Domain Security
  slug: bertis-domain-security
  summary_line: TLSv1.2
slug: bertis
tags:
- Biotechnology
- Proteomics
- Precision Medicine
- Artificial Intelligence
- South Korea
website: https://www.bertis.com/
---
