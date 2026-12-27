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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Overland provides an open source GPS tracking API documented on its website.
  name: Overland API
  slug: overland-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/overland/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/overland/hosts/overland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/overland-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/happytechca/overland-android/releases
- group: auth
  href: https://artifacts.apis.io/overland/security/overland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overland-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://overland.p3k.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aaronpk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://overland.p3k.app/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://overland.p3k.app/#api
- group: operate
  title: ''
  type: Support
  url: https://overland.p3k.app/#contact
- group: other
  href: https://artifacts.apis.io/overland/privacy/overland-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/overland-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: No machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found on the provider’s hosts.
  evidence:
  - status: 200
    url: https://overland.p3k.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Overland provides an open source GPS tracking app for iPhone that logs location data and sends it to a user‑controlled server. The app works offline, batches data for later upload, and offers extensive configuration of CoreLocation settings. It is maintained by Aaron Parecki and the community, with source code on GitHub. Overland aims to give users full control over their location history while providing a simple interface for developers to integrate custom back‑ends.
image: https://overland.p3k.app/images/og-image.png
layout: provider
modified: '2026-10-28'
name: Overland
nav: Providers
network: true
overview: 'Overland is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GPS, Open Source, iOS, Location Tracking, and Privacy.


  Overland''s developer surface includes changelog, API reference, support, and 7 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 13.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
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
    developer_ergonomics: 12.1
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/overland/overland-2026-11-03T140821.png
security:
- kind: domain-security
  name: Overland Domain Security
  slug: overland-domain-security
  summary_line: TLSv1.3
slug: overland
tags:
- GPS
- Open Source
- iOS
- Location Tracking
- Privacy
website: https://overland.p3k.app/
---
