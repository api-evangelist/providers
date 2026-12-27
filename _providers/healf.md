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
  type: Website
  url: https://healf.mx
- group: company
  title: ''
  type: LinkedIn
  url: https://mx.linkedin.com/company/healf-mx
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/healf-mx
- group: auth
  href: https://artifacts.apis.io/healf/security/healf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healf-domain-security.yml
created: '2026-07-17'
description: Healf (healf.mx) is a Mexico City-based InsurTech startup founded in 2022 that offers an AI-based SaaS platform to simplify, explain, and manage medical / health insurance policies. Using generative AI, natural language processing, and information-retrieval models, the platform automates repetitive inquiries, provides 24/7 conversational support to insurance brokers, and gives the insured comprehensive insight into their policy details for better-informed decisions. For brokers and doctors it streamlines communication and automates processes, improving transparency and traceability for insurers. Healf is a 500 Global portfolio company (Somos Lucha Batch 19), also backed by Blue Zone Ventures. This profile currently has no public API, developer portal, or machine-readable specification surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/healf.png
layout: provider
modified: '2026-07-19'
name: Healf
nav: Providers
network: true
overview: Healf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Health Insurance, and Artificial Intelligence.
random_paper: 32
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 16.6
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.75
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healf/healf-2026-07-25T220826.png
security:
- kind: domain-security
  name: Healf Domain Security
  slug: healf-domain-security
  summary_line: TLSv1.3 · DMARC
slug: healf
tags:
- Company
- Insurtech
- Insurance
- Health Insurance
- Artificial Intelligence
- Software-as-a-Service
- Mexico
- Brokerage
website: https://healf.mx
---
