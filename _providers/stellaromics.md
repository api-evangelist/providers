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
- group: agent
  href: https://artifacts.apis.io/stellaromics/llms/stellaromics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellaromics-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stellaromics.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://stellaromics.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://stellaromics.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://stellaromics.com/team/
- group: company
  title: ''
  type: Blog
  url: https://stellaromics.com/blog/
- group: other
  href: https://artifacts.apis.io/stellaromics/hosts/stellaromics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stellaromics-hosts.yml
- group: other
  href: https://artifacts.apis.io/stellaromics/vendors/stellaromics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stellaromics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stellaromics/security/stellaromics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellaromics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellaromics.com
created: '2026-12-18'
description: Stellaromics provides the Pyxa platform, an integrated system for true 3D spatial multi‑omics analysis of thick tissue up to 100 µm. The platform combines sample preparation, automated volumetric confocal imaging, data analysis, and visualization for researchers studying tissue biology, including neuroscience and cancer applications.
image: https://stellaromics.com/wp-content/uploads/2025/01/instrument-render-v2.png
layout: provider
modified: '2026-12-18'
name: Stellaromics
nav: Providers
network: true
overview: 'Stellaromics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Spatial Biology, Multiomics, 3D Imaging, Neuroscience, and Cancer Research.


  Stellaromics'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Stellaromics Domain Security
  slug: stellaromics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stellaromics
tags:
- Spatial Biology
- Multiomics
- 3D Imaging
- Neuroscience
- Cancer Research
- Genomics
website: https://stellaromics.com
---
