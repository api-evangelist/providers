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
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dropbox/hackpad/issues
- group: auth
  href: https://artifacts.apis.io/hackpad/security/hackpad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hackpad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hackpad.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dropbox/hackpad
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dropbox/hackpad
created: '2026-07-17'
description: Hackpad was a web-based real-time collaborative wiki and document editor, built on the open-source Etherpad codebase, that let teams write and edit documents together simultaneously. It was acquired by Dropbox in April 2014 and its underlying platform was released as open source under the Apache 2.0 license at github.com/dropbox/hackpad. The hosted hackpad.com service was wound down after Dropbox folded the team's work into Dropbox Paper, and the public service was discontinued in 2017. This API Evangelist profile tracks Hackpad as a historical, now-defunct portfolio company surfaced from the a16z portfolio; there is no live production API surface remaining, and the durable public artifact is the open-source repository.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hackpad.png
layout: provider
modified: '2026-09-16'
name: Hackpad
nav: Providers
network: true
overview: Hackpad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Documents, Wiki, and Real-Time Editing.
random_paper: 36
score:
  band: minimal
  composite: 0.0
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
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hackpad Domain Security
  slug: hackpad-domain-security
  summary_line: no transport/DNS hardening detected
slug: hackpad
tags:
- Company
- Collaboration
- Documents
- Wiki
- Real-Time Editing
- Productivity
- Open Source
- Defunct
website: https://hackpad.com
---
