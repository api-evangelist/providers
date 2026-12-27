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
  url: https://www.clariumhealth.com/newsroom/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.clariumhealth.com
- group: company
  title: ''
  type: About
  url: https://www.clariumhealth.com/company
- group: company
  title: ''
  type: Blog
  url: https://www.clariumhealth.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clariumhealth.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.clariumhealth.com/login
- group: start
  title: ''
  type: SignUp
  url: https://www.clariumhealth.com/demo
- group: auth
  href: https://artifacts.apis.io/clarium/security/clarium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarium-domain-security.yml
- group: other
  href: https://artifacts.apis.io/clarium/privacy/clarium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clarium-privacy-policy.yml
created: '2026-07-17'
description: 'Clarium is a healthcare supply chain resiliency company founded in early 2020 during the COVID-19 pandemic and headquartered in New York City. Its AI-powered platform, Astra OS, unifies real-time data from hospitals and their suppliers across systems of record, then layers data-enabled workflow apps on top: Disruption Monitoring to detect and resolve supply chain disruptions faster, Substitute Management to automate product approvals, and Procedure Card Optimization to standardize and cut cost. Clarium has raised $43M+ (including a $27M Series A led by General Catalyst, with Northzone among its backers) and works with leading health systems such as Mount Sinai, Ochsner Health, Allina Health, and Yale New Haven.'
image: https://www.clariumhealth.com/hubfs/Clarium%20Logo%20-%20Black.png
layout: provider
modified: '2026-10-06'
name: Clarium
nav: Providers
network: true
overview: 'Clarium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Supply Chain, and Data.


  Clarium''s developer surface includes engineering blog, signup flow, and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clarium/clarium-2026-07-25T205512.png
security:
- kind: domain-security
  name: Clarium Domain Security
  slug: clarium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clarium
tags:
- Company
- Healthcare
- Artificial Intelligence
- Supply Chain
- Data
- Automation
- Hospitals
- Analytics
website: https://www.clariumhealth.com
---
