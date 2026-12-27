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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Rhythms Agentic Access
  operation_count: 31
  slug: rhythms-agentic-access
  summary_line: 31 operations · 17 acting
api_count: 1
apis:
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The access_requests API from Rhythms — 3 operation(s) for access_requests.
  name: Rhythms Access Requests API
  slug: rhythms-access-requests-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The chat_refresh_threads API from Rhythms — 1 operation(s) for chat_refresh_threads.
  name: Rhythms Chat Refresh Threads API
  slug: rhythms-chat-refresh-threads-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The connector_requests API from Rhythms — 1 operation(s) for connector_requests.
  name: Rhythms Connector Requests API
  slug: rhythms-connector-requests-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The data_sources API from Rhythms — 1 operation(s) for data_sources.
  name: Rhythms Data Sources API
  slug: rhythms-data-sources-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The documents API from Rhythms — 4 operation(s) for documents.
  name: Rhythms Documents API
  slug: rhythms-documents-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The explorer_views API from Rhythms — 1 operation(s) for explorer_views.
  name: Rhythms Explorer Views API
  slug: rhythms-explorer-views-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The labels API from Rhythms — 2 operation(s) for labels.
  name: Rhythms Labels API
  slug: rhythms-labels-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The mention_access_checks API from Rhythms — 1 operation(s) for mention_access_checks.
  name: Rhythms Mention Access Checks API
  slug: rhythms-mention-access-checks-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The notifications API from Rhythms — 1 operation(s) for notifications.
  name: Rhythms Notifications API
  slug: rhythms-notifications-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The objectives API from Rhythms — 1 operation(s) for objectives.
  name: Rhythms Objectives API
  slug: rhythms-objectives-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The teams API from Rhythms — 6 operation(s) for teams.
  name: Rhythms Teams API
  slug: rhythms-teams-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The time_periods API from Rhythms — 2 operation(s) for time_periods.
  name: Rhythms Time Periods API
  slug: rhythms-time-periods-api
- baseURL: https://api.rhythms.ai
  baseurl_source: declared
  description: The users API from Rhythms — 1 operation(s) for users.
  name: Rhythms Users API
  slug: rhythms-users-api
artifact_total: 34
collections:
- collection_type: open
  name: Rhythms (params in:body) access_requests API
  slug: open-rhythms-access-requests-api
- collection_type: open
  name: Rhythms (params in:body) access_requests chat_refresh_threads API
  slug: open-rhythms-chat-refresh-threads-api
- collection_type: open
  name: Rhythms (params in:body) access_requests connector_requests API
  slug: open-rhythms-connector-requests-api
- collection_type: open
  name: Rhythms (params in:body) access_requests data_sources API
  slug: open-rhythms-data-sources-api
- collection_type: open
  name: Rhythms (params in:body) access_requests documents API
  slug: open-rhythms-documents-api
- collection_type: open
  name: Rhythms (params in:body) access_requests explorer_views API
  slug: open-rhythms-explorer-views-api
- collection_type: open
  name: Rhythms (params in:body) access_requests labels API
  slug: open-rhythms-labels-api
- collection_type: open
  name: Rhythms (params in:body) access_requests mention_access_checks API
  slug: open-rhythms-mention-access-checks-api
- collection_type: open
  name: Rhythms (params in:body) access_requests notifications API
  slug: open-rhythms-notifications-api
- collection_type: open
  name: Rhythms (params in:body) access_requests objectives API
  slug: open-rhythms-objectives-api
- collection_type: open
  name: Rhythms (params in:body) access_requests teams API
  slug: open-rhythms-teams-api
- collection_type: open
  name: Rhythms (params in:body) access_requests time_periods API
  slug: open-rhythms-time-periods-api
- collection_type: open
  name: Rhythms (params in:body) access_requests users API
  slug: open-rhythms-users-api
common:
- group: other
  href: https://artifacts.apis.io/rhythms/capabilities/rhythms-capability-edges.yml
  title: Rhythms Business Capability Map
  type: CapabilityMap
  url: capabilities/rhythms-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/rhythms/overlays/rhythms-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rhythms-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/rhythms/security/rhythms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhythms-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rhythms/agentic-access/rhythms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rhythms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rhythms/authentication/rhythms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rhythms-authentication.yml
- group: design
  href: https://artifacts.apis.io/rhythms/conventions/rhythms-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rhythms-conventions.yml
- group: design
  href: https://artifacts.apis.io/rhythms/conformance/rhythms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rhythms-conformance.yml
- group: design
  href: https://artifacts.apis.io/rhythms/lifecycle/rhythms-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rhythms-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/rhythms/mcp/rhythms-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rhythms-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rhythms/llms/rhythms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rhythms-llms.txt
- group: agent
  href: https://artifacts.apis.io/rhythms/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.rhythms.ai/
- group: start
  title: ''
  type: SignUp
  url: https://app.rhythms.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.rhythms.ai/auth/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://app.rhythms.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://app.rhythms.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.rhythms.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.rhythms.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://app.rhythms.ai/faq
- group: build
  title: ''
  type: Integrations
  url: https://app.rhythms.ai/product/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rhythms.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rhythms.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://help.rhythms.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.rhythms.ai/blog/
- group: other
  href: https://artifacts.apis.io/rhythms/compliance/rhythms-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rhythms-compliance.yml
created: '2026-07-17'
description: Rhythms is an AI operating partner for teams, built by the team behind Ally.io and Microsoft Viva Goals. It automates business reviews, pre-briefs, reports, and OKR/goal tracking, surfaces execution risks early, and keeps organizational alignment visible across hundreds of connected business tools. Rhythms exposes a multi-tenant REST API (api.rhythms.ai) covering documents, teams, users, labels, OKR objectives and time periods, data sources, connector and access requests, and explorer views, with page-based pagination and a Ransack-based filtering DSL. It also supports custom Model Context Protocol (MCP) integrations so agents can connect to the platform. Backed by Accel.
image: https://www.rhythms.ai/favicon.ico
layout: provider
modified: '2026-07-21'
name: Rhythms
nav: Providers
network: true
overview: 'Rhythms publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Access Requests API, Chat Refresh Threads API, Connector Requests API, and 10 more. Tagged areas include Company, Artificial Intelligence, Productivity, Goal Tracking, and OKRs.


  The Rhythms catalog on APIs.io includes 1 Spectral governance ruleset.


  Rhythms'' developer surface includes authentication, signup flow, pricing, engineering blog, support, documentation, and 19 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Rhythms API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 3
  slug: rhythms-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 32.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 46.5
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/rhythms/rhythms-2026-09-02T153809.png
security:
- kind: authentication
  name: Rhythms Authentication
  slug: rhythms-authentication
  summary_line: undocumented · 0 schemes
- kind: domain-security
  name: Rhythms Domain Security
  slug: rhythms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rhythms Trust Center
  slug: rhythms-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Create and manage Rhythms documents
  slug: rhythms-manage-documents
  url: https://artifacts.apis.io/rhythms/skills/rhythms-manage-documents.md
- name: Manage Rhythms teams and members
  slug: rhythms-manage-teams
  url: https://artifacts.apis.io/rhythms/skills/rhythms-manage-teams.md
- name: Track OKR objectives and time periods
  slug: rhythms-track-okrs
  url: https://artifacts.apis.io/rhythms/skills/rhythms-track-okrs.md
slug: rhythms
tags:
- Company
- Artificial Intelligence
- Productivity
- Goal Tracking
- OKRs
- Workflow Automation
- Team Collaboration
- Business Reviews
- MCP
- Workflows
- Business Intelligence
website: https://www.rhythms.ai/
---
