---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://github.com/hcengineering/huly.core
  baseurl_source: declared
  description: The @hcengineering/api-client Node.js package provides typed programmatic access to the Huly Platform. It exposes a WebSocket client (connect) holding a persistent transactor connection and a REST cli
  name: Huly Platform SDK
  slug: huly-platform-sdk
- baseURL: https://huly.io
  baseurl_source: spec
  description: Managed, hosted Huly offered as Huly Cloud with usage-tiered workspaces (Common, Rare, Epic, Legendary, and custom Enterprise plans). Cloud workspaces run the same platform and are reachable programma
  name: Huly Cloud
  slug: huly-cloud
- baseURL: https://github.com/hcengineering/huly.core
  baseurl_source: declared
  description: Tracker is Huly's project and issue management module (subtasks, milestones, templates, custom workflows) with optional two-way GitHub Issues/Projects sync. Issues, projects, and related objects are a
  name: Huly Tracker
  slug: huly-tracker
- baseURL: https://github.com/hcengineering/huly.core
  baseurl_source: declared
  description: Documents is Huly's collaborative knowledge-management module for rich-text documents with code blocks and real-time editing. Document content is modeled as platform markup and accessed through the Hu
  name: Huly Documents
  slug: huly-documents
artifact_total: 9
collections:
- collection_type: open
  name: Huly Platform API
  slug: open-huly
common:
- group: company
  title: ''
  type: Blog
  url: https://huly.io/blog
- group: auth
  href: https://artifacts.apis.io/huly/security/huly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huly-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hcengineering
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hardcoreeng
- group: company
  title: ''
  type: Website
  url: https://huly.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.huly.io/
- group: commercial
  href: https://artifacts.apis.io/huly/plans/huly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/huly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/huly/rate-limits/huly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/huly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/huly/finops/huly-finops.yml
  title: ''
  type: FinOps
  url: finops/huly-finops.yml
created: '2026-06-21'
description: Huly is an open-source, all-in-one project management and team collaboration platform (an alternative to Linear, Jira, Slack, and Notion) built around modules like Tracker and Documents. Programmatic access is delivered primarily as a Node.js SDK (@hcengineering/api-client) that connects to the platform transactor over WebSocket or REST, rather than a broad public HTTP API. Huly is available as free, self-hostable open source (github.com/hcengineering) and as managed Huly Cloud.
finops:
- has_sources: true
  method: generated
  name: Huly Finops
  primary_unit: ''
  service_category: Project Management and Collaboration
  slug: huly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/huly.png
layout: provider
modified: '2026-10-06'
name: Huly
nav: Providers
network: true
overview: 'Huly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Platform SDK, Cloud, Tracker, and 1 more. Tagged areas include Project Management, Collaboration, Open Source, Productivity, and SDK.


  Huly''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
plans:
- name: Huly Plans Pricing
  plan_count: 6
  slug: huly-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 4
  name: Huly Rate Limits
  slug: huly-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 21.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 19.3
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/huly/huly-2026-07-25T221637.png
security:
- kind: domain-security
  name: Huly Domain Security
  slug: huly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: huly
tags:
- Project Management
- Collaboration
- Open Source
- Productivity
- SDK
website: https://huly.io/
---
