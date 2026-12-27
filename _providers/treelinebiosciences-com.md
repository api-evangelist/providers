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
  href: https://artifacts.apis.io/treelinebiosciences-com/hosts/treelinebiosciences-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/treelinebiosciences-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/treelinebiosciences-com/vendors/treelinebiosciences-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/treelinebiosciences-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://treeline.bio/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://treeline.bio/news
- group: other
  title: ''
  type: Leadership
  url: https://treeline.bio/team
- group: company
  title: ''
  type: Blog
  url: https://treeline.bio/blog/medicines-in-the-making-introducing-our-first-clinical-programs
- group: auth
  href: https://artifacts.apis.io/treelinebiosciences-com/security/treelinebiosciences-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treelinebiosciences-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://treelinebiosciences.com
- group: other
  href: https://artifacts.apis.io/treelinebiosciences-com/privacy/treelinebiosciences-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/treelinebiosciences-com-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://treelinebiosciences.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Treeline Biosciences, Inc. develops medicines by matching disease targets with proven drug approaches, using in‑house R&D, computational tools, and machine‑learning models. It focuses on oncology, immunology, and neurology, creating development candidates such as inhibitors, protein degraders, and antibody‑drug conjugates for serious diseases. The company conducts research at its U.S. and EU facilities and advances only the most promising candidates to human testing.
image: https://cdn.sanity.io/images/jrj1zxd5/production/0797fd72179b6edc8f077a4a6a31085d56a41539-2400x1260.png?w=1200&h=630&fit=max&auto=format
layout: provider
modified: '2026-10-22'
name: Treeline Biosciences
nav: Providers
network: true
overview: 'Treeline Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Oncology, Immunology, Neurology, and Preclinical Research.


  Treeline Biosciences'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 7.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/treelinebiosciences-com/treelinebiosciences-com-2026-11-03T145042.png
security:
- kind: domain-security
  name: Treeline Biosciences Domain Security
  slug: treelinebiosciences-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: treelinebiosciences-com
tags:
- Oncology
- Immunology
- Neurology
- Preclinical Research
website: http://treelinebiosciences.com
---
