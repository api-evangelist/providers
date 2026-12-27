---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Deepnote Agentic Access
  operation_count: 12
  slug: deepnote-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- description: Publish and embed Deepnote notebooks and data apps in external sites and dashboards via shareable embed/app URLs. This is a publishing/embedding surface rather than a JSON REST API.
  name: Deepnote Embed
  slug: embed-api
- baseURL: https://api.deepnote.com/v2
  baseurl_source: declared
  description: Legacy endpoint to trigger execution of an existing notebook.
  name: Deepnote Execute (v1) API
  slug: deepnote-execute-v1-api
- baseURL: https://api.deepnote.com/v2
  baseurl_source: declared
  description: Information about the calling API key and its workspace.
  name: Deepnote Me API
  slug: deepnote-me-api
- baseURL: https://api.deepnote.com/v2
  baseurl_source: declared
  description: Notebooks, their blocks, runs, and schedules.
  name: Deepnote Notebooks API
  slug: deepnote-notebooks-api
- baseURL: https://api.deepnote.com/v2
  baseurl_source: declared
  description: Projects and their contents.
  name: Deepnote Projects API
  slug: deepnote-projects-api
- baseURL: https://api.deepnote.com/v2
  baseurl_source: declared
  description: Notebook executions.
  name: Deepnote Runs API
  slug: deepnote-runs-api
artifact_total: 21
collections:
- collection_type: open
  name: Deepnote Public Execute (v1) Execute (v1) Execute (v1) API
  slug: open-deepnote-execute-v1-api
- collection_type: open
  name: Deepnote Public Execute (v1) Execute (v1) Me API
  slug: open-deepnote-me-api
- collection_type: open
  name: Deepnote Public Execute (v1) Execute (v1) Notebooks API
  slug: open-deepnote-notebooks-api
- collection_type: open
  name: Deepnote Public Execute (v1) Execute (v1) Projects API
  slug: open-deepnote-projects-api
- collection_type: open
  name: Deepnote Public Execute (v1) Execute (v1) Runs API
  slug: open-deepnote-runs-api
- collection_type: open
  name: Deepnote Public API
  slug: open-deepnote
common:
- group: agent
  href: https://artifacts.apis.io/deepnote/agentic-access/deepnote-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepnote-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deepnote/security/deepnote-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deepnote-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deepnote/security/deepnote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepnote-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deepnote/authentication/deepnote-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepnote-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepnote
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deepnote
- group: company
  title: ''
  type: Website
  url: https://deepnote.com
- group: docs
  title: ''
  type: Documentation
  url: https://deepnote.com/docs
- group: commercial
  href: https://artifacts.apis.io/deepnote/plans/deepnote-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepnote-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deepnote/rate-limits/deepnote-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepnote-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deepnote/finops/deepnote-finops.yml
  title: ''
  type: FinOps
  url: finops/deepnote-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://deepnote.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepnote/agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/deepnote/deepnote
created: '2026-06-20'
description: Deepnote is a collaborative data-science notebook and analytics/app platform. Its Public API v2 (preview) lets you programmatically run notebooks, poll execution runs, and manage projects, notebooks, files, and integrations, with notebooks also embeddable as data apps. Authentication is a workspace API key sent as a Bearer token.
finops:
- has_sources: true
  method: generated
  name: Deepnote Finops
  primary_unit: ''
  service_category: Analytics and Data Science
  slug: deepnote-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deepnote.png
layout: provider
mcp_servers:
- description: Remote MCP server at deepnote.com over HTTP.
  name: Deepnote MCP Server
  slug: deepnote
modified: '2026-06-20'
name: Deepnote
nav: Providers
network: true
overview: 'Deepnote publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Execute (v1) API, Me API, Notebooks API, and 3 more. Tagged areas include Data Science, Notebooks, Analytics, Collaboration, and Data Apps.


  The Deepnote catalog on APIs.io includes 1 Spectral governance ruleset.


  Deepnote''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Deepnote Plans Pricing
  plan_count: 3
  slug: deepnote-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Deepnote Rate Limits
  slug: deepnote-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Deepnote API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: deepnote-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.9
    developer_ergonomics: 37.7
    discoverability: 60.0
    operational_transparency: 21.4
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deepnote/deepnote-2026-10-11T103645.png
security:
- kind: authentication
  name: Deepnote Authentication
  slug: deepnote-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Deepnote Domain Security
  slug: deepnote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deepnote Vulnerability Disclosure
  slug: deepnote-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: deepnote
tags:
- Data Science
- Notebooks
- Analytics
- Collaboration
- Data Apps
website: https://deepnote.com
---
