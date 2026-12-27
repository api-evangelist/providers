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
  href: https://artifacts.apis.io/bsos/security/bsos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bsos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bsos.co
- group: company
  title: ''
  type: Blog
  url: https://bsos.co/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://bsos.notion.site/SUPLEX-Help-Center-3b2128ba4c6f4c6a984f39b02ef84a4f
created: '2026-07-17'
description: BSOS is a Web3 infrastructure company building compliant financial rails across emerging markets and institutional finance. It operates two core lines of business - compliant stablecoin payment networks for cross-border USD settlement in emerging markets (starting with Latin America), and institutional-grade real-world asset (RWA) tokenization systems for leading financial institutions in Asia. Its products include Velaro for cross-border USD payments, RWA SuiteX for asset tokenization, and SUPLEX for supply chain finance. BSOS is a portfolio company backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bsos.png
layout: provider
modified: '2026-07-18'
name: BSOS
nav: Providers
network: true
overview: 'BSOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Blockchain, Stablecoins, and Payments.


  BSOS''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 19.5
      score: 2.0
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bsos/bsos-2026-07-25T204012.png
security:
- kind: domain-security
  name: BSOS Domain Security
  slug: bsos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bsos
tags:
- Company
- Web3
- Blockchain
- Stablecoins
- Payments
- Tokenization
- RWA
- Financial Services
website: https://bsos.co
---
