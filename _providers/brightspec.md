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
api_count: 1
apis:
- description: Brightspec provides a developer API for accessing spectroscopy data and instrument control. Documentation is limited to marketing pages without a machine‑readable spec.
  name: Brightspec API
  slug: brightspec-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/brightspec/hosts/brightspec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brightspec-hosts.yml
- group: other
  href: https://artifacts.apis.io/brightspec/vendors/brightspec-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brightspec-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brightspec.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://brightspec.com/blog
- group: auth
  href: https://artifacts.apis.io/brightspec/security/brightspec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightspec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brightspec.com
- group: other
  href: https://artifacts.apis.io/brightspec/privacy/brightspec-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightspec-privacy-policy.yml
coverage:
  checked: '2026-10-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; the site only provides marketing pages.
  evidence:
  - status: 200
    url: https://brightspec.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Brightspec provides advanced molecular rotational resonance (MRR) spectroscopy instruments, consumables, and software solutions for analytical chemistry. Their platform offers high‑resolution spectral analysis for pharmaceuticals, food & beverage, cosmetics, and chemical industries, enabling precise identification, quantitation, and chiral analysis of compounds. Brightspec’s offerings include hardware such as SpectraMRR, IsoMRR, NanoMRR, and software like BrightHub and Edgar, supporting comprehensive analytical workflows.
image: https://brightspec.com/hubfs/Logos/BrightSpec%20Logo%20Social.png
layout: provider
modified: '2026-10-06'
name: Brightspec
nav: Providers
network: true
overview: 'Brightspec is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Spectroscopy, Molecular Analysis, Pharmaceuticals, Chemicals, and Consumer Goods.


  Brightspec''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.5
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
screenshot: https://apis.io/screenshots/brightspec/brightspec-2026-11-03T122632.png
security:
- kind: domain-security
  name: Brightspec Domain Security
  slug: brightspec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightspec
tags:
- Spectroscopy
- Molecular Analysis
- Pharmaceuticals
- Chemicals
- Consumer Goods
- Instruments
- Software
- Consumables
website: https://brightspec.com
---
