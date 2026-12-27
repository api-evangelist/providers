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
  url: https://healx.ai/
- group: company
  title: ''
  type: Blog
  url: https://healx.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://healx.ai/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healx.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/healx
- group: auth
  href: https://artifacts.apis.io/healx/security/healx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healx-domain-security.yml
created: '2026-07-17'
description: Healx is a Cambridge, UK clinical-stage biotechnology company that uses artificial intelligence to discover and develop new treatments for rare diseases. Its Healnet platform pairs generative AI with drug-discovery and rare-disease expertise to build a biomedical knowledge graph from public and proprietary sources - biomedical literature, disease and biochemical datasets, clinical trials and patents - and to identify novel uses for known compounds. Founded by David Brown and Tim Guilliams, Healx advances its own therapeutic pipeline (including its NF1 lead candidate HLX-1502) and partners with pharma companies such as Sanofi. Healx does not currently publish a public developer API; this profile tracks its identity and public web surface in the API Evangelist network.
image: https://healx.ai/android-icon-192x192.png
layout: provider
modified: '2026-07-19'
name: Healx
nav: Providers
network: true
overview: 'Healx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Drug Discovery, Rare Disease, and Biotechnology.


  Healx''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.88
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healx/healx-2026-07-25T220845.png
security:
- kind: domain-security
  name: Healx Domain Security
  slug: healx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: healx
tags:
- Company
- Artificial Intelligence
- Drug Discovery
- Rare Disease
- Biotechnology
- Healthcare
- Life Sciences
- Machine Learning
website: https://healx.ai/
---
