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
  href: https://artifacts.apis.io/xgenomes/hosts/xgenomes-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xgenomes-hosts.yml
- group: other
  href: https://artifacts.apis.io/xgenomes/vendors/xgenomes-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xgenomes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xgenomes/security/xgenomes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xgenomes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xgenomes.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xgenomes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xgenomes/
coverage:
  checked: '2026-12-24'
  detail: The xgenomes.com Webflow site is a two-page marketing and careers site for its One Box sequencing instrument with no docs, API, developer or llms.txt links, api.xgenomes.com does not resolve, and the GitHub org holds only four Julia imaging-analysis libraries.
  evidence:
  - status: 200
    url: https://www.xgenomes.com/
  - status: 404
    url: https://www.xgenomes.com/llms.txt
  - status: 404
    url: https://www.xgenomes.com/sitemap.xml
  - status: 200
    url: https://github.com/xgenomes
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: XGenomes is an early-stage Y Combinator-backed genomics company in Cambridge, MA (with a Cambridge, UK location) building a new DNA sequencing platform, the One Box, that uses super-resolution fluorescence imaging and machine learning to read genetic and epigenetic signals at single-molecule resolution for precision healthcare. It publishes no developer program, API or documentation.
layout: provider
modified: '2026-12-24'
name: XGenomes
nav: Providers
network: true
overview: XGenomes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Genomics, Sequencing, precision healthcare, Multiomics, and Artificial Intelligence.
random_paper: 30
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.52
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XGenomes Domain Security
  slug: xgenomes-domain-security
  summary_line: TLSv1.3 · HSTS
slug: xgenomes
tags:
- Genomics
- Sequencing
- precision healthcare
- Multiomics
- Artificial Intelligence
website: https://www.xgenomes.com/
---
