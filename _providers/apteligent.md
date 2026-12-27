---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/apteligent/hosts/apteligent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apteligent-hosts.yml
- group: other
  title: VMware
  type: ParentCompany
  url: https://apis.io/providers/vmware/
coverage:
  checked: '2026-11-25'
  detail: apteligent.com no longer resolves and www.apteligent.com 301-redirects to a VMware Workspace ONE Intelligence product page; the product lives on under successor Omnissa.
  evidence:
  - status: 301
    url: https://www.apteligent.com/
  - status: 0
    url: https://apteligent.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Apteligent (originally Crittercism, founded 2011 by Andrew Levy, Robert Kwok, and Jeeyun Kim, rebranded to Apteligent in 2016) was a mobile application performance management platform that provided real-time crash reporting, diagnostics, service monitoring, and user-engagement analytics across iOS, Android, hybrid, and HTML5 apps. Backed by GV (Google Ventures), Opus Capital, and Shasta Ventures (~$48.7M raised), the company was acquired by VMware on 2017-05-15 and folded into the Workspace ONE digital-workspace platform. Following VMware''s 2024 end-user-computing spin-off, the technology now ships under the Omnissa Intelligence brand. The independent Apteligent developer surface has been retired: apteligent.com no longer resolves at the apex and www.apteligent.com 301-redirects to omnissa.com; there is no live standalone API, documentation, or developer portal to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apteligent.png
layout: provider
modified: '2026-11-25'
name: Apteligent
nav: Providers
network: true
overview: Apteligent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Mobile, Application Performance Monitoring, and Crash Reporting.
random_paper: 29
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: apteligent
tags:
- Company
- Enterprise
- Mobile
- Application Performance Monitoring
- Crash Reporting
- Mobile Analytics
- Acquired
- Defunct
---
