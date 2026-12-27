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
  href: https://artifacts.apis.io/noble/security/noble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.benoble.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.benoble.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.benoble.io/
- group: docs
  title: ''
  type: APIReference
  url: https://benoble.io/resources/api-documentation
- group: start
  title: ''
  type: Login
  url: https://app.benoble.io/
- group: company
  title: ''
  type: Blog
  url: https://www.benoble.io/product-updates/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.benoble.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benoble.io/legal/privacy
- group: agent
  href: https://artifacts.apis.io/noble/llms/noble-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noble-llms.txt
created: '2026-07-17'
description: Noble (operated by Benga Inc.) is a no-code risk and credit decisioning platform that provides risk infrastructure for the full customer lifecycle. Fintech companies, lenders, and banks use Noble to verify customer identity, aggregate and assess credit and financial-health data from multiple sources, build and launch automated underwriting and decisioning workflows with a no-code Workflow Builder, and monitor customer behavior and creditworthiness over time. Noble exposes this capability as a SaaS platform, an API, and an embeddable widget, plus pre-built data-partner integrations, so teams can build, launch, and scale digital financial products faster. Founded in 2021 and based in San Mateo, California, Noble is a Y Combinator company backed by Insight Partners, Paradigm, and Polychain.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/noble.png
layout: provider
modified: '2026-07-20'
name: Noble
nav: Providers
network: true
overview: 'Noble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Risk Management, Credit Decisioning, Underwriting, and Fintech.


  Noble''s developer surface includes documentation, API reference, engineering blog, and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 16.6
      score: 3.3
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Noble Domain Security
  slug: noble-domain-security
  summary_line: DMARC
slug: noble
tags:
- Company
- Risk Management
- Credit Decisioning
- Underwriting
- Fintech
- Financial Services
- Identity Verification
- Lending
- No-Code
website: https://www.benoble.io/
---
