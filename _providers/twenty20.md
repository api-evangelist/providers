---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://twenty20.com'', ''status'': 301, ''note'': ''declared website redirects to https://elements.envato.com/ — a different registrable domain (twenty20.com -> envato.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Envato
  type: ParentCompany
  url: https://apis.io/providers/envato/
- group: company
  title: ''
  type: Website
  url: https://twenty20.com
- group: auth
  href: https://artifacts.apis.io/twenty20/security/twenty20-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twenty20-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/twenty20/llms/twenty20-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twenty20-llms.txt
created: '2026-07-17'
description: Twenty20 was a crowdsourced stock photography marketplace that sourced authentic, mobile-first imagery from a community of smartphone photographers, backed by Bullpen Capital, Canaan Partners, and Version One Ventures. The company was acquired by Envato in 2021 and no longer operates a standalone product - twenty20.com now permanently redirects to Envato Elements, and no public API, developer portal, or first-party SDKs remain (probed 2026-07-21).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/twenty20.png
layout: provider
modified: '2026-07-21'
name: Twenty20
nav: Providers
network: true
overview: Twenty20 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Stock Photos, Photography, Creative Assets, and Marketplace.
random_paper: 21
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.77
  coverage:
    artifact_dirs: 4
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twenty20/twenty20-2026-09-02T164612.png
security:
- kind: domain-security
  name: Twenty20 Domain Security
  slug: twenty20-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: twenty20
tags:
- Company
- Stock Photos
- Photography
- Creative Assets
- Marketplace
- Acquired
website: https://twenty20.com
---
