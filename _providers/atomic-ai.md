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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://atomic.ai/
- group: company
  title: ''
  type: About
  url: https://atomic.ai/about/
- group: other
  title: ''
  type: Technology
  url: https://atomic.ai/technology/
- group: company
  title: ''
  type: Blog
  url: https://atomic.ai/news/
- group: company
  title: ''
  type: Careers
  url: https://atomic.ai/careers/
- group: company
  title: ''
  type: Partnering
  url: https://atomic.ai/partnering/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomic.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atomic-ai-rna/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AtomicAICo
- group: auth
  href: https://artifacts.apis.io/atomic-ai/security/atomic-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atomic-ai/well-known/atomic-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atomic-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/atomic-ai/privacy/atomic-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomic-ai-privacy-policy.yml
created: '2026-07-17'
description: Atomic AI is a biotechnology company fusing machine learning with structural biology to unlock RNA drug discovery. Founded in 2017 by Raphael Townshend and based in San Francisco, the company builds ATOM-1, an AI foundation model that predicts the three-dimensional structure of RNA to enable the discovery and optimization of RNA-targeted small molecules and RNA-based medicines for previously undruggable targets, including certain cancers and neurodegenerative diseases. Atomic AI pairs its proprietary 3D RNA structure engine with large-scale in-house wet-lab assays. It is backed by Playground Global, 8VC, Greylock, and others. Atomic AI operates as a proprietary R&D drug-discovery platform and does not currently publish a public developer API, SDKs, or API documentation; this profile captures its public identity and web-surface signals for the API Evangelist network.
image: https://atomic.ai/wp-content/uploads/2024/04/logo-dark.svg
layout: provider
modified: '2026-07-18'
name: Atomic AI
nav: Providers
network: true
overview: 'Atomic AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Biotechnology, Drug Discovery, and RNA.


  Atomic AI''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.7
  coverage:
    artifact_dirs: 8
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomic-ai/atomic-ai-2026-07-25T201603.png
security:
- kind: domain-security
  name: Atomic AI Domain Security
  slug: atomic-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atomic-ai
tags:
- Company
- Deep Tech
- Biotechnology
- Drug Discovery
- RNA
- Machine Learning
- Life Sciences
- Artificial Intelligence
website: https://atomic.ai/
---
