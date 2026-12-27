---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Podio Agentic Access
  operation_count: 6
  slug: podio-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- description: REST API providing complete programmatic access to Podio apps, items, workspaces, organizations, users, tasks, files, comments, and webhooks. Authentication uses OAuth2 with several supported flows (s
  name: Podio REST API
  slug: rest-api
- baseURL: https://api.podio.com
  baseurl_source: declared
  description: Podio application definitions.
  name: Podio Applications API
  phrasing_intents:
  - id: getApp
    intent: Get an app's configuration
    question: What fields and configuration does a Podio app have?
  phrasing_ops: 1
  slug: podio-applications-api
- baseURL: https://api.podio.com
  baseurl_source: declared
  description: Webhooks.
  name: Podio Hooks API
  phrasing_intents:
  - id: createHook
    intent: Subscribe a webhook to an object
    question: How do I get notified when an item is created on a contact?
  phrasing_ops: 1
  slug: podio-hooks-api
- baseURL: https://api.podio.com
  baseurl_source: declared
  description: Items (records) inside Podio applications.
  name: Podio Items API
  phrasing_intents:
  - id: addNewItem
    intent: Create an item in an app
    question: How do I add a new record to a Podio app?
  - id: getItem
    intent: Get an item
    question: How do I look up one item by its ID?
  phrasing_ops: 2
  slug: podio-items-api
- baseURL: https://api.podio.com
  baseurl_source: declared
  description: Work tasks.
  name: Podio Tasks API
  phrasing_intents:
  - id: createTask
    intent: Create a task
    question: How do I create a task in Podio?
  phrasing_ops: 1
  slug: podio-tasks-api
- baseURL: https://api.podio.com
  baseurl_source: declared
  description: OAuth 2.0 authorization endpoints.
  name: Podio O Auth API
  phrasing_intents:
  - id: getAccessToken
    intent: Exchange credentials for an access token
    question: How do I get an access token for the Podio API with a client ID and secret?
  phrasing_ops: 1
  slug: podio-oauth-api
artifact_total: 19
collections:
- collection_type: open
  name: Podio Applications API
  slug: open-podio-applications-api
- collection_type: open
  name: Podio Applications Hooks API
  slug: open-podio-hooks-api
- collection_type: open
  name: Podio Applications Items API
  slug: open-podio-items-api
- collection_type: open
  name: Podio Applications OAuth API
  slug: open-podio-oauth-api
- collection_type: open
  name: Podio Applications Tasks API
  slug: open-podio-tasks-api
- collection_type: open
  name: Podio API
  slug: open-podio
common:
- group: other
  href: https://artifacts.apis.io/podio/capabilities/podio-capability-edges.yml
  title: Podio Business Capability Map
  type: CapabilityMap
  url: capabilities/podio-capability-edges.yml
- group: other
  title: Citrix
  type: ParentCompany
  url: https://apis.io/providers/citrix/
- group: agent
  href: https://artifacts.apis.io/podio/agentic-access/podio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/podio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/podio/security/podio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/podio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/podio/security/podio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/podio/authentication/podio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/podio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/podio/scopes/podio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/podio-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/citrix-work-collaboration-solutions
- group: company
  title: ''
  type: Website
  url: https://www.podio.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.podio.com
- group: operate
  title: ''
  type: Help Center
  url: https://help.podio.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.podio.com/site/en/premium
- group: start
  title: ''
  type: Signup
  url: https://podio.com/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.podio.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/podio
- group: docs
  title: ''
  type: Progress Podio Docs
  url: https://docs.sharefile.com/en-us/podio.html
created: '2026-05-11'
description: Podio is a flexible work management and collaboration platform (originally acquired by Citrix in 2012, and now part of Progress Software following the October 2024 acquisition of ShareFile and Podio) that lets teams build custom apps, workspaces, and workflows for project management, CRM, and internal operations. The Podio API offers a complete programmable interface to all Podio functionality including apps, items, tasks, workspaces, users, files, and webhooks, with official client libraries available for PHP, .NET, Ruby, Java, Python, Android, and Objective-C.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podio.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.podio.com over HTTP.
  name: Podio MCP Server
  slug: podio
modified: '2026-05-11'
name: Podio
nav: Providers
network: true
overview: 'Podio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Applications API, Hooks API, Items API, and 3 more. Tagged areas include Work Management, Collaboration, Project Management, CRM, and Workflows.


  The Podio catalog on APIs.io includes 1 Spectral governance ruleset.


  Podio''s developer surface includes authentication, documentation, pricing, signup flow, and 12 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Podio API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: podio-rules
scopes:
- name: Podio Scopes
  scope_count: 5
  slug: podio-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 25.6
    discoverability: 68.3
    operational_transparency: 28.6
  previous_composite: 35.5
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
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/podio/podio-2026-06-20T191835.png
security:
- kind: authentication
  name: Podio Authentication
  slug: podio-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Podio Domain Security
  slug: podio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Podio Vulnerability Disclosure
  slug: podio-vulnerability-disclosure
  summary_line: no policy recorded
slug: podio
tags:
- Work Management
- Collaboration
- Project Management
- CRM
- Workflows
- Custom Apps
website: https://www.podio.com
---
