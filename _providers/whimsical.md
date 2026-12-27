---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Whimsical Agentic Access
  operation_count: 5
  slug: whimsical-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: 'Limited-beta REST API. Endpoints are read-oriented and use POST verbs: `users.get`, `teams.list`, `comments.list`, `files.list`, `files.get`. Authentication is OAuth 2.1, with credentials issued by Wh'
  name: Whimsical API (Beta)
  slug: whimsical-api-beta
- description: Whimsical exposes SCIM 2.0 (and only SCIM) for programmatic user provisioning; there is no separate REST endpoint for user management. Available on plans with SCIM support (Enterprise).
  name: Whimsical SCIM 2.0 API
  slug: whimsical-scim
- baseURL: https://whimsical.com/api
  baseurl_source: declared
  description: The Comments.list API from Whimsical — 1 operation(s) for comments.list.
  name: Whimsical Comments.list API
  slug: whimsical-comments-list-api
- baseURL: https://whimsical.com/api
  baseurl_source: declared
  description: The Files.get API from Whimsical — 1 operation(s) for files.get.
  name: Whimsical Files.get API
  slug: whimsical-files-get-api
- baseURL: https://whimsical.com/api
  baseurl_source: declared
  description: The Files.list API from Whimsical — 1 operation(s) for files.list.
  name: Whimsical Files.list API
  slug: whimsical-files-list-api
- baseURL: https://whimsical.com/api
  baseurl_source: declared
  description: The Teams.list API from Whimsical — 1 operation(s) for teams.list.
  name: Whimsical Teams.list API
  slug: whimsical-teams-list-api
- baseURL: https://whimsical.com/api
  baseurl_source: declared
  description: The Users.get API from Whimsical — 1 operation(s) for users.get.
  name: Whimsical Users.get API
  slug: whimsical-users-get-api
artifact_total: 23
collections:
- collection_type: open
  name: Whimsical API (Beta) Comments.list API
  slug: open-whimsical-comments-list-api
- collection_type: open
  name: Whimsical API (Beta) Comments.list Files.get API
  slug: open-whimsical-files-get-api
- collection_type: open
  name: Whimsical API (Beta) Comments.list Files.list API
  slug: open-whimsical-files-list-api
- collection_type: open
  name: Whimsical API (Beta) Comments.list Teams.list API
  slug: open-whimsical-teams-list-api
- collection_type: open
  name: Whimsical API (Beta) Comments.list Users.get API
  slug: open-whimsical-users-get-api
- collection_type: open
  name: Whimsical API (Beta)
  slug: open-whimsical
common:
- group: agent
  href: https://artifacts.apis.io/whimsical/agentic-access/whimsical-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whimsical-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/whimsical/security/whimsical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/whimsical-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/whimsical/security/whimsical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whimsical-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/whimsical/authentication/whimsical-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whimsical-authentication.yml
- group: auth
  href: https://artifacts.apis.io/whimsical/scopes/whimsical-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/whimsical-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whimsicalcode
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/whimsical
- group: company
  title: ''
  type: Website
  url: https://whimsical.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://whimsical.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://help.whimsical.com/integrations
- group: commercial
  href: https://artifacts.apis.io/whimsical/plans/whimsical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whimsical-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whimsical/rate-limits/whimsical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whimsical-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/whimsical/finops/whimsical-finops.yml
  title: ''
  type: FinOps
  url: finops/whimsical-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://whimsical.com/_next_public/feed.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whimsicalcode/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/whimsicalcode/wlens
created: '2026-05-08'
description: Whimsical is a visual workspace for boards, mind maps, flowcharts, wireframes, and documents. The Whimsical API is in limited beta with read-only endpoints for users, teams, comments, and files; user provisioning is exposed only through SCIM 2.0.
finops:
- has_sources: true
  method: generated
  name: Whimsical Finops
  primary_unit: ''
  service_category: Collaboration
  slug: whimsical-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/whimsical.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.whimsical.com over HTTP.
  name: Whimsical MCP Server
  slug: whimsical
modified: '2026-05-08'
name: Whimsical
nav: Providers
network: true
overview: 'Whimsical publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Comments.list API, Files.get API, Files.list API, and 4 more. Tagged areas include Collaboration, Diagramming, Flowcharts, Wireframes, and Mind Maps.


  The Whimsical catalog on APIs.io includes 1 Spectral governance ruleset.


  Whimsical''s developer surface includes authentication, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Whimsical Plans Pricing
  plan_count: 1
  slug: whimsical-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Whimsical Rate Limits
  slug: whimsical-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Whimsical API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: whimsical-rules
scopes:
- name: Whimsical Scopes
  scope_count: 0
  slug: whimsical-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.16
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 29.5
    discoverability: 68.3
    operational_transparency: 19.0
  previous_composite: 33.2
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
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/whimsical/whimsical-2026-06-20T201434.png
security:
- kind: authentication
  name: Whimsical Authentication
  slug: whimsical-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Whimsical Domain Security
  slug: whimsical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Whimsical Vulnerability Disclosure
  slug: whimsical-vulnerability-disclosure
  summary_line: no policy recorded
slug: whimsical
tags:
- Collaboration
- Diagramming
- Flowcharts
- Wireframes
- Mind Maps
website: https://whimsical.com/
---
