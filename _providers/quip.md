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
api_count: 3
apis:
- description: REST API for programmatically managing Quip threads, documents, spreadsheets, messages, folders, and users. Supports OAuth 2.0 access tokens passed as a Bearer token in the Authorization header.
  name: Quip Automation API
  slug: automation-api
- description: Administrative REST API for managing organization-level Quip resources including company configuration, audit events, and user provisioning.
  name: Quip Admin API
  slug: admin-api
- description: SCIM 2.0 API for automated user provisioning, deprovisioning, and group management from identity providers into Quip.
  name: Quip SCIM API
  slug: scim-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/quip/security/quip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quip-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/salesforce-quip
- group: company
  title: ''
  type: Website
  url: https://quip.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://quip.com/dev/
- group: docs
  title: ''
  type: Documentation
  url: https://quip.com/dev/automation/documentation
- group: start
  title: ''
  type: Console
  url: https://quip.com/dev/console/
- group: company
  title: ''
  type: Blog
  url: https://quip.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quip
- group: other
  title: ''
  type: Parent Company
  url: https://www.salesforce.com/
created: '2026-05-11'
description: Quip is a Salesforce-owned collaborative productivity platform that combines documents, spreadsheets, chat, and tasks into a single workspace tightly integrated with the Salesforce CRM. It enables teams to embed live data, collaborate in real time, and automate workflows across deal collaboration, account planning, and sales operations. The Quip Automation API is a REST interface for creating and managing threads, documents, messages, folders, and users with OAuth 2.0 Bearer token authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quip.png
layout: provider
modified: '2026-05-11'
name: Quip
nav: Providers
network: true
overview: 'Quip is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Productivity, Documents, Spreadsheets, and Team Chat.


  Quip''s developer surface includes documentation, developer console, engineering blog, and 6 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.13
  coverage:
    artifact_dirs: 6
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quip/quip-2026-06-20T192438.png
security:
- kind: domain-security
  name: Quip Domain Security
  slug: quip-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quip
tags:
- Collaboration
- Productivity
- Documents
- Spreadsheets
- Team Chat
- Salesforce
website: https://quip.com
---
