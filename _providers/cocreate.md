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
- description: Cocreate provides post‑production software APIs as described in the Getting Started documentation.
  name: Cocreate API
  slug: cocreate-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cocreate/hosts/cocreate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cocreate-hosts.yml
- group: other
  href: https://artifacts.apis.io/cocreate/vendors/cocreate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cocreate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cocreate.so/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cocreate.so/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.cocreate.so/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cocreate.so/getting-started
- group: auth
  href: https://artifacts.apis.io/cocreate/security/cocreate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cocreate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cocreate.so
coverage:
  checked: '2026-12-14'
  detail: Getting Started page returns HTML rendered via JavaScript with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.cocreate.so/getting-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Cocreate provides post-production software for assistant editors, synchronizing multicam footage, reading camera reports, labeling scenes and takes, and building edit‑ready projects for industry‑standard tools such as Avid Media Composer, DaVinci Resolve, Adobe Premiere Pro, and Final Cut Pro. The platform streamlines collaborative workflows, enabling efficient media management and rapid turnaround for video production teams.
image: https://www.cocreate.so/opengraph-image.png
layout: provider
modified: '2026-12-14'
name: Cocreate
nav: Providers
network: true
overview: 'Cocreate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Post‑Production, Collaboration, and Media.


  Cocreate''s developer surface includes engineering blog, getting-started guide, and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 11.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cocreate Domain Security
  slug: cocreate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cocreate
tags:
- Company
- Video
- Post‑Production
- Collaboration
- Media
- Software
website: https://cocreate.so
---
