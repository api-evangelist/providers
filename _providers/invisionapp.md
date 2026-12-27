---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.invisionapp.com'', ''status'': 301, ''note'': ''declared website redirects to https://miro.com:443/ — a different registrable domain (invisionapp.com -> miro.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/invisionapp/security/invisionapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invisionapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.invisionapp.com
created: '2026-07-17'
description: 'InVision (InVisionApp, Inc.) was a digital product design collaboration platform founded in 2011 by Clark Valberg and Ben Nadel. It built a suite of tools for prototyping, design handoff, and real-time collaboration — including interactive prototypes, Inspect/Specs for developer handoff, DSM (Design System Manager), Boards, and the Freehand online whiteboard. At its peak InVision was valued near two billion dollars and backed by Battery Ventures, Accel, Tiger Global, and others, serving product design teams as a challenger to Adobe. As Figma surged, InVision''s business declined: it sold the Freehand whiteboard product to Miro in 2023, and wound down all remaining services on December 31, 2024, after which customer content was permanently deleted. The invisionapp.com domain now redirects to Miro. InVision historically exposed a public REST API with OAuth and webhooks for its design platform, but that developer surface has been retired along with the product.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/invisionapp.png
layout: provider
modified: '2026-07-19'
name: InVisionApp
nav: Providers
network: true
overview: InVisionApp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Product Design, Prototyping, and Design Collaboration.
random_paper: 0
score:
  band: minimal
  composite: 0.0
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invisionapp/invisionapp-2026-08-07T170949.png
security:
- kind: domain-security
  name: InVisionApp Domain Security
  slug: invisionapp-domain-security
  summary_line: TLSv1.3 · HSTS
slug: invisionapp
tags:
- Company
- Design
- Product Design
- Prototyping
- Design Collaboration
- Design Systems
- Developer Tools
- Defunct
website: https://www.invisionapp.com
---
