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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://store.anycubic.com/blogs/3d-printing-guides
- group: company
  title: ''
  type: BlogRSS
  url: https://store.anycubic.com/blogs/3d-printing-guides.atom
- group: agent
  href: https://artifacts.apis.io/anycubic/llms/anycubic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anycubic-llms.txt
- group: agent
  href: https://artifacts.apis.io/anycubic/well-known/anycubic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anycubic-well-known.yml
- group: other
  href: https://artifacts.apis.io/anycubic/hosts/anycubic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anycubic-hosts.yml
- group: other
  href: https://artifacts.apis.io/anycubic/vendors/anycubic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anycubic-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://store.anycubic.com/policies/terms-of-service
- group: company
  title: ''
  type: Newsroom
  url: https://store.anycubic.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/anycubic/security/anycubic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anycubic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anycubic.com
- group: commercial
  href: https://artifacts.apis.io/anycubic/terms/anycubic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anycubic-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/anycubic/data-license/anycubic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anycubic-data-license.yml
coverage:
  checked: 2026-09-25
  detail: No public developer program or API documentation found; attempts to fetch OpenAPI at api.anycubic.com returned no content.
  evidence:
  - status: 0
    url: https://api.anycubic.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-09-25'
description: 'Anycubic is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://www.anycubic.com/k3c2.jpg
layout: provider
modified: '2026-10-06'
name: Anycubic
nav: Providers
network: true
overview: 'Anycubic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Printing, FDM Printers, LCD Printers, Resin Materials, and Filament Materials.


  Anycubic''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anycubic/anycubic-2026-10-11T095821.png
security:
- kind: domain-security
  name: Anycubic Domain Security
  slug: anycubic-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anycubic
tags:
- 3D Printing
- FDM Printers
- LCD Printers
- Resin Materials
- Filament Materials
- 3D Printing Accessories
- 3D Printing Software
website: https://www.anycubic.com
---
