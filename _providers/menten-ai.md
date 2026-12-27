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
  url: https://menten.ai
- group: company
  title: ''
  type: About
  url: https://menten.ai/about
- group: other
  title: ''
  type: Technology
  url: https://menten.ai/technology
- group: company
  title: ''
  type: Blog
  url: https://menten.ai/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://menten.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/menten-ai/security/menten-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/menten-ai-domain-security.yml
- group: other
  href: https://artifacts.apis.io/menten-ai/privacy/menten-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/menten-ai-privacy-policy.yml
created: '2026-07-17'
description: Menten AI is a biotechnology company pioneering generative AI for peptide drug design. Its MAUD 1.0 platform designs peptide macrocycles de novo for complex, previously undruggable targets by combining generative AI with physics-based models and quantum simulations, reporting nanomolar potency, oral bioavailability, cell permeability, and a greater-than-90% hit rate. The company operates through enterprise partnerships with pharmaceutical organizations rather than a public developer platform, and at the time of this profile publishes no public API, SDK, or developer documentation. Surfaced as a portfolio company of Uncork Capital and added to the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/menten-ai.png
layout: provider
modified: '2026-07-20'
name: Menten AI
nav: Providers
network: true
overview: 'Menten AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Generative AI, and Peptides.


  Menten AI''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/menten-ai/menten-ai-2026-08-07T172527.png
security:
- kind: domain-security
  name: Menten AI Domain Security
  slug: menten-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: menten-ai
tags:
- Company
- Biotechnology
- Drug Discovery
- Generative AI
- Peptides
- Machine Learning
- Life Sciences
- Quantum Simulation
website: https://menten.ai
---
