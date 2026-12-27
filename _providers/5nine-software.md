---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://5nine.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.acronis.com/en/products/cloud-manager/ — a different registrable domain (5nine.com -> acronis.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: auth
  href: https://artifacts.apis.io/5nine-software/security/5nine-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/5nine-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://5nine.com/
created: '2026-07-17'
description: '5nine Software, Inc. was a US-based cybersecurity and cloud-management company that built the leading management and security platform for Microsoft Hyper-V and Microsoft Azure environments, letting managed service providers monitor and manage on-premises Hyper-V clusters and Azure instances from a single console. The company was backed by Insight Partners and was acquired by Acronis in December 2019, after which its technology was folded into the Acronis Cyber Platform and is now offered as Acronis Cloud Manager. 5nine no longer operates as an independent vendor: its domain (5nine.com) permanently redirects to the Acronis Cloud Manager product page and it publishes no standalone developer portal, API, or SDKs.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/5nine-software.png
layout: provider
modified: '2026-07-17'
name: 5Nine Software
nav: Providers
network: true
overview: 5Nine Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Hyper-V, Cloud Management, and Microsoft Azure.
random_paper: 39
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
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
screenshot: https://apis.io/screenshots/5nine-software/5nine-software-2026-07-25T181220.png
security:
- kind: domain-security
  name: 5Nine Software Domain Security
  slug: 5nine-software-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: 5nine-software
tags:
- Company
- Cybersecurity
- Hyper-V
- Cloud Management
- Microsoft Azure
- Managed Service Providers
- Acquired
website: https://5nine.com/
---
