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
  href: https://artifacts.apis.io/sniprbiome/hosts/sniprbiome-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sniprbiome-hosts.yml
- group: other
  href: https://artifacts.apis.io/sniprbiome/vendors/sniprbiome-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sniprbiome-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sniprbiome.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.sniprbiome.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.sniprbiome.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sniprbiome
- group: auth
  href: https://artifacts.apis.io/sniprbiome/security/sniprbiome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sniprbiome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sniprbiome.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.sniprbiome.com
  reason: no-developer-program
  state: none
created: '2026-12-22'
description: Sniprbiome, branded as SNIPR BIOME, is a CRISPR microbiome company focused on developing CRISPR‑based medicines aimed at providing effective and safe treatments for difficult‑to‑treat diseases. Their mission emphasizes innovative gene‑editing therapies to modulate the human microbiome, targeting a range of health conditions with future‑oriented research and clinical development.
image: http://static1.squarespace.com/static/68d106887056c731a8673361/t/68d1071fc60e98756dfe15de/1758529311652/neg_col.png?format=1500w
layout: provider
modified: '2026-12-22'
name: Sniprbiome
nav: Providers
network: true
overview: 'Sniprbiome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, CRISPR, Microbiome, and Healthcare.


  Sniprbiome''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 6.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.99
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sniprbiome Domain Security
  slug: sniprbiome-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sniprbiome
tags:
- Company
- Biotechnology
- CRISPR
- Microbiome
- Healthcare
website: https://www.sniprbiome.com
---
