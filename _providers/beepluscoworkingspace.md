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
- description: API for Beeplus coworking space platform
  name: Beeplus API
  slug: beeplus-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/beepluscoworkingspace/hosts/beepluscoworkingspace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beepluscoworkingspace-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beeplus.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beeplus.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.beeplus.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.beeplus.io/
- group: auth
  href: https://artifacts.apis.io/beepluscoworkingspace/security/beepluscoworkingspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beepluscoworkingspace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beeplus.io
- group: commercial
  href: https://artifacts.apis.io/beepluscoworkingspace/terms/beepluscoworkingspace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beepluscoworkingspace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beepluscoworkingspace/privacy/beepluscoworkingspace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beepluscoworkingspace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beepluscoworkingspace/eligibility/beepluscoworkingspace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beepluscoworkingspace-eligibility.yml
coverage:
  checked: '2026-09-27'
  detail: Help documentation at https://help.beeplus.io/ loads HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://help.beeplus.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Beeplus provides agile management solutions for service teams, offering a platform that integrates process mapping, training, and productivity tools to boost efficiency and client satisfaction. Founded in 2017, it serves companies seeking transformational agile practices across Brazil and beyond.
image: https://beeplus.io/blog/wp-content/uploads/2024/07/Frame-34214-700x488.png
layout: provider
modified: '2026-09-27'
name: Beepluscoworkingspace
nav: Providers
network: true
overview: 'Beepluscoworkingspace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agile, Management, Software-as-a-Service, and Brazil.


  Beepluscoworkingspace''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beepluscoworkingspace/beepluscoworkingspace-2026-10-11T101736.png
security:
- kind: domain-security
  name: Beepluscoworkingspace Domain Security
  slug: beepluscoworkingspace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beepluscoworkingspace
tags:
- Company
- Agile
- Management
- Software-as-a-Service
- Brazil
website: https://beeplus.io
---
