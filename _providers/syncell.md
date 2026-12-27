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
- group: other
  href: https://artifacts.apis.io/syncell/hosts/syncell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/syncell-hosts.yml
- group: other
  href: https://artifacts.apis.io/syncell/vendors/syncell-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/syncell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/syncell/security/syncell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syncell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.syncell.com/
- group: company
  title: ''
  type: Blog
  url: https://www.syncell.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.syncell.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.syncell.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.syncell.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.syncell.com/about-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/syncell
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@SyncellMicroscoop/videos
coverage:
  checked: '2026-12-24'
  detail: Syncell sells the Microscoop spatial-proteomics instrument and Synlight/Synpull reagent kits; www.syncell.com links no developer docs or API, api./docs./developer.syncell.com do not resolve in DNS, and the only JSON surface is the stock WordPress REST index (/wp-json/, CMS and plugin namespaces), which is not a Syncell product API.
  evidence:
  - status: 200
    url: https://www.syncell.com/wp-json/
  - status: 0
    url: https://api.syncell.com/
  - status: 0
    url: https://docs.syncell.com/
  - status: 403
    url: https://syncell.com/mcp
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: Syncell Inc. is a life science technology company based in Livermore, California, established in 2020, that builds microscopy-directed spatial proteomics tools. Its Microscoop platform (Microscoop Mint) and proprietary Synlight and Synpull reagent kits enable photoproximity labeling and spatial protein purification at subcellular regions of interest in fixed cells and FFPE or fresh frozen tissue, for proteomic discovery of biomarkers, drug targets and cell states. Syncell does not publish a public developer API.
layout: provider
modified: '2026-12-24'
name: Syncell
nav: Providers
network: true
overview: 'Syncell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Proteomics, Spatial Biology, and Microscopy.


  Syncell''s developer surface includes engineering blog, support, YouTube channel, and 8 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Syncell Domain Security
  slug: syncell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: syncell
tags:
- Company
- Life Sciences
- Proteomics
- Spatial Biology
- Microscopy
- Biotechnology
- Research Instruments
website: https://www.syncell.com/
---
