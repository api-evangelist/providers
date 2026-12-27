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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/genesis-medtech/security/genesis-medtech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesis-medtech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.genesismedtech.com
- group: company
  title: ''
  type: About
  url: https://www.genesismedtech.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.genesismedtech.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.genesismedtech.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genesismedtech.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/genesis-medtech/privacy/genesis-medtech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genesis-medtech-privacy-policy.yml
created: '2026-07-17'
description: Genesis MedTech is a global medical device company founded in Singapore in 2019, building and commercializing advanced clinical solutions across surgical, vascular intervention, and structural heart categories. It operates a vertically integrated platform that sources global medical technologies, develops them through in-house and partner R&D, manufactures at scale, and distributes across more than 30 countries. Its portfolio includes the J-Valve structural heart system, the iReach Omnia articulating powered surgical stapler, and neurovascular and peripheral vascular intervention product lines. Genesis MedTech is a portfolio company of Hongshan (formerly Sequoia Capital China). It publishes a corporate and product marketing presence only; no public developer program, API, or technical documentation surface was found during enrichment.
image: https://www.genesismedtech.com/wp-content/uploads/2025/02/genesis-logo.webp
layout: provider
modified: '2026-07-19'
name: Genesis Medtech
nav: Providers
network: true
overview: 'Genesis Medtech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Surgical, and Structural Heart.


  Genesis Medtech''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genesis-medtech/genesis-medtech-2026-07-25T215611.png
security:
- kind: domain-security
  name: Genesis Medtech Domain Security
  slug: genesis-medtech-domain-security
  summary_line: TLSv1.3
slug: genesis-medtech
tags:
- Company
- Healthcare
- Medical Devices
- Surgical
- Structural Heart
- Vascular Intervention
- Medical Technology
website: https://www.genesismedtech.com
---
