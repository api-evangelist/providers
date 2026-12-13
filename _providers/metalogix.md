---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - '{''url'': ''https://www.metalogix.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.quest.com/metalogix/ — a different registrable domain (metalogix.com -> quest.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 0
common:
- group: company
  title: ''
  type: Website
  url: https://www.metalogix.com/
- group: other
  title: ''
  type: Product
  url: https://www.quest.com/metalogix/
- group: docs
  title: ''
  type: Documentation
  url: https://support.quest.com/technical-documents/content-matrix
- group: operate
  title: ''
  type: Support
  url: https://www.quest.com/community/metalogix-content-matrix
created: '2026-07-17'
description: Metalogix was an independent software vendor providing migration, management, and security solutions for Microsoft SharePoint and Office 365, best known for its Content Matrix SharePoint-to-SharePoint migration tool. Quest Software acquired Metalogix in June 2018, and the metalogix.com domain now redirects to Quest, where the products live on as the Metalogix Content Matrix line. The tooling is delivered as a desktop console with PowerShell cmdlets that drive the supported SharePoint APIs; it does not publish an independent public REST API, OpenAPI definition, developer portal, or client SDK. This profile is retained for network/portfolio lineage.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metalogix.png
layout: provider
modified: '2026-07-20'
name: Metalogix
nav: Providers
network: true
overview: 'Metalogix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SharePoint, Microsoft 365, Content Migration, and Content Management.


  Metalogix''s developer surface includes documentation, support, and 2 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 2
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metalogix/metalogix-2026-10-11T190952.png
slug: metalogix
tags:
- Company
- SharePoint
- Microsoft 365
- Content Migration
- Content Management
- Enterprise Software
- Acquired
website: https://www.metalogix.com/
---
