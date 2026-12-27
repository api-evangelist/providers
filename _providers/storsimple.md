---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''http://www.storsimple.com/'', ''status'': 301, ''note'': ''declared website redirects to https://learn.microsoft.com/en-us/previous-versions/azure/storage/files/storage-files-migration-storsimple-8000 — a different registrable domain (storsimple.com -> microsoft.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Azure Resource Manager REST API for managing StorSimple device managers, devices, volumes, backup policies, and jobs under the Microsoft.StorSimple resource provider. Retired (end-of-life December 202
  name: Azure StorSimple Management REST API
  slug: azure-storsimple-management-rest-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/storsimple/security/storsimple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storsimple-domain-security.yml
- group: build
  href: https://artifacts.apis.io/storsimple/packages/storsimple-packages.yml
  title: ''
  type: Packages
  url: packages/storsimple-packages.yml
- group: build
  href: https://artifacts.apis.io/storsimple/packages/storsimple-packages.yml
  title: ''
  type: SDKs
  url: packages/storsimple-packages.yml
- group: design
  href: https://artifacts.apis.io/storsimple/lifecycle/storsimple-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/storsimple-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/storsimple/lifecycle/storsimple-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/storsimple-lifecycle.yml
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/storsimple/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/storsimple/
- group: company
  title: ''
  type: Website
  url: http://www.storsimple.com/
created: '2026-07-17'
description: StorSimple was a Santa Clara, California hybrid cloud storage company founded in 2009 by Ursheet Parikh and Guru Pangal. Its appliances combined primary storage, tiered cloud archiving, deduplication, compression, and encryption behind iSCSI/SMB interfaces, backed by $31.5M from Index Ventures, Redpoint Ventures, Ignition Partners, and Mayfield Fund. Microsoft acquired StorSimple in November 2012 and folded it into Azure as Azure StorSimple (8000 series physical and virtual arrays, plus the StorSimple Data Manager). The product is managed through Azure Resource Manager under the Microsoft.StorSimple resource provider and its REST API. Azure StorSimple reached end-of-life in December 2022 and is out of support; Microsoft directs customers to Azure File Sync and Azure Files.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/storsimple.png
layout: provider
modified: '2026-07-21'
name: StorSimple
nav: Providers
network: true
overview: 'StorSimple is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Cloud Storage, Hybrid Cloud, and Data Management.


  StorSimple''s developer surface includes documentation, API reference, and 6 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 15.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 15.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/storsimple/storsimple-2026-09-02T160936.png
security:
- kind: authentication
  name: StorSimple Authentication
  slug: storsimple-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StorSimple Domain Security
  slug: storsimple-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storsimple
tags:
- Company
- Storage
- Cloud Storage
- Hybrid Cloud
- Data Management
- Enterprise Storage
- Microsoft Azure
- Acquired
website: http://www.storsimple.com/
---
