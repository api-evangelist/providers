---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  - '{''url'': ''https://www.zenput.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.crunchtime.com/operations-execution — a different registrable domain (zenput.com -> crunchtime.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'RESTful HTTP API for the Zenput operations-execution platform — retrieve activity/form submissions (including large-batch paged retrieval), manage locations, users, user roles, teams, tasks, sensors, '
  name: Zenput API
  slug: zenput-api
artifact_total: 3
common:
- group: other
  title: Crunchtime
  type: ParentCompany
  url: https://apis.io/providers/crunchtime/
- group: auth
  href: https://artifacts.apis.io/zenput/security/zenput-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenput-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zenput.com
- group: company
  title: ''
  type: Website
  url: https://www.zenput.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zenput.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.zenput.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zenput.com/docs/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.crunchtime.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenput
- group: auth
  href: https://artifacts.apis.io/zenput/authentication/zenput-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenput-authentication.yml
- group: agent
  href: https://artifacts.apis.io/zenput/llms/zenput-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenput-llms.txt
- group: agent
  href: https://artifacts.apis.io/zenput/well-known/zenput-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenput-well-known.yml
- group: design
  href: https://artifacts.apis.io/zenput/conventions/zenput-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenput-conventions.yml
- group: design
  href: https://artifacts.apis.io/zenput/lifecycle/zenput-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zenput-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zenput/changelog/zenput-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zenput-changelog.yml
- group: start
  href: https://artifacts.apis.io/zenput/sandbox/zenput-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zenput-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/zenput/mcp/zenput-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zenput-mcp.yml
created: '2026-07-17'
description: Zenput (now Crunchtime Ops Execution) is an operations-execution platform for multi-unit restaurant and convenience-store operators, used across 60,000+ locations in 100+ countries to run task management, audits and food-safety compliance, temperature monitoring, food-prep labeling, and store-level operational workflows. Zenput exposes a RESTful HTTP API (documented at developer.zenput.com) for submissions/form data, locations, users and roles, teams, tasks, sensors, calendar events / operating hours, general attributes, and field-business-consultant (FBC) assignments. The API authenticates with a per-user X-API-TOKEN header, is versioned in the URL path (v1 and v3), and provides a large-batch submissions retrieval flow with token-based paging plus a staging environment for testing. Zenput was acquired by Crunchtime in 2022 and continues to operate its developer platform under the Zenput brand.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenput.png
layout: provider
modified: '2026-07-21'
name: Zenput
nav: Providers
network: true
overview: 'Zenput is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant Operations, Operations Execution, Food Safety, and Compliance.


  Zenput''s developer surface includes documentation, API reference, getting-started guide, support, authentication, changelog, sandbox, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.13
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 21.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenput/zenput-2026-09-02T171616.png
security:
- kind: authentication
  name: Zenput Authentication
  slug: zenput-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zenput Domain Security
  slug: zenput-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zenput
tags:
- Company
- Restaurant Operations
- Operations Execution
- Food Safety
- Compliance
- Task Management
- Convenience Stores
- Field Operations
- Restaurant Technology
website: https://www.zenput.com
---
