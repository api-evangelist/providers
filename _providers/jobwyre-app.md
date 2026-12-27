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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Jobwyre platform
  name: Jobwyre API
  slug: api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/jobwyre-app/changelog/jobwyre-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jobwyre-app-changelog.yml
- group: agent
  href: https://artifacts.apis.io/jobwyre-app/llms/jobwyre-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobwyre-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobwyre-app/well-known/jobwyre-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobwyre-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobwyre-app/hosts/jobwyre-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobwyre-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobwyre-app/vendors/jobwyre-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobwyre-app-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://jobwyre.app/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.jobwyre.app/
- group: auth
  href: https://artifacts.apis.io/jobwyre-app/security/jobwyre-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobwyre-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobwyre.app/
- group: company
  title: ''
  type: Blog
  url: https://jobwyre.app/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sikandarrali/jobwyre-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobwyre.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobwyre.app/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.jobwyre.app/v1/graphql
  - status: 401
    url: https://jobwyre.app/api/mcp
  - status: 200
    url: https://jobwyre.app/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: Jobwyre is an AI‑enhanced job application tracker that lets users organize applications, sync interview calendars, and interact with AI assistants like Claude or ChatGPT to read and update their job board. The platform offers a free tier with limited daily API writes and paid plans for unlimited automation, providing REST API access, AI‑driven assistance, and calendar integration for a streamlined job‑search experience.
image: https://jobwyre.app/og-image.png
layout: provider
modified: '2026-11-13'
name: Jobwyre
nav: Providers
network: true
overview: 'Jobwyre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job Application Tracker, Calendar Sync, REST API, and Job Search Tools.


  Jobwyre''s developer surface includes changelog, documentation, engineering blog, and 10 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobwyre-app/jobwyre-app-2026-12-08T221928.png
security:
- kind: domain-security
  name: Jobwyre Domain Security
  slug: jobwyre-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jobwyre-app
tags:
- Job Application Tracker
- Calendar Sync
- REST API
- Job Search Tools
website: https://jobwyre.app/
---
