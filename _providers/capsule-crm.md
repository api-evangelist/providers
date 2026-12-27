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
    agent_skills: false
    agentic_access: derived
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 19.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Capsule CRM Agentic Access
  operation_count: 48
  slug: capsule-crm-agentic-access
  summary_line: 48 operations · 24 acting
api_count: 4
apis:
- description: REST API for managing Capsule parties (contacts and organisations), opportunities, projects (cases), tasks, users, tags, and custom fields. Each request must include an Authorization Bearer token obta
  name: Capsule CRM API v2
  slug: v2-api
- baseURL: https://api.capsulecrm.com/api/v2/
  baseurl_source: declared
  description: The Entries API from Capsule CRM — 2 operation(s) for entries.
  name: Capsule CRM Entries API
  slug: capsule-crm-entries-api
- baseURL: https://api.capsulecrm.com/api/v2/
  baseurl_source: declared
  description: The Opportunities API from Capsule CRM — 3 operation(s) for opportunities.
  name: Capsule CRM Opportunities API
  slug: capsule-crm-opportunities-api
- baseURL: https://api.capsulecrm.com/api/v2/
  baseurl_source: declared
  description: The Parties API from Capsule CRM — 4 operation(s) for parties.
  name: Capsule CRM Parties API
  slug: capsule-crm-parties-api
- baseURL: https://api.capsulecrm.com/api/v2/
  baseurl_source: declared
  description: The Projects API from Capsule CRM — 2 operation(s) for projects.
  name: Capsule CRM Projects API
  slug: capsule-crm-projects-api
- baseURL: https://api.capsulecrm.com/api/v2/
  baseurl_source: declared
  description: The Tasks API from Capsule CRM — 2 operation(s) for tasks.
  name: Capsule CRM Tasks API
  slug: capsule-crm-tasks-api
artifact_total: 17
collections:
- collection_type: open
  name: Capsule CRM API v2 Entries API
  slug: open-capsule-crm-entries-api
- collection_type: open
  name: Capsule CRM API v2 Entries Opportunities API
  slug: open-capsule-crm-opportunities-api
- collection_type: open
  name: Capsule CRM API v2 Entries Parties API
  slug: open-capsule-crm-parties-api
- collection_type: open
  name: Capsule CRM API v2 Entries Projects API
  slug: open-capsule-crm-projects-api
- collection_type: open
  name: Capsule CRM API v2 Entries Tasks API
  slug: open-capsule-crm-tasks-api
- collection_type: open
  name: Capsule CRM API v2
  slug: open-capsule-crm
common:
- group: other
  href: https://artifacts.apis.io/capsule-crm/capabilities/capsule-crm-capability-edges.yml
  title: Capsule CRM Business Capability Map
  type: CapabilityMap
  url: capabilities/capsule-crm-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/capsule-crm/overlays/capsule-opportunities-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capsule-opportunities-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/capsule-crm/overlays/capsule-parties-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capsule-parties-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/capsule-crm/overlays/capsule-projects-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/capsule-projects-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/capsule-crm/agentic-access/capsule-crm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/capsule-crm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/capsule-crm/security/capsule-crm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capsule-crm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/capsule-crm/authentication/capsule-crm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/capsule-crm-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://capsulecrm.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.capsulecrm.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.capsulecrm.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://capsulecrm.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://capsulecrm.com/signup/
- group: operate
  title: ''
  type: Support
  url: https://support.capsulecrm.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/capsule-crm
- group: company
  title: ''
  type: Blog
  url: https://capsulecrm.com/blog/
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://capsulecrm.com/blog/what-if-you-could-just-ask-your-crm-introducing-capsule-mcp/
created: '2026-05-11'
description: Capsule is a simple online CRM for small and midsize businesses that manages contacts, sales pipelines, tasks, projects, and email integration with a focus on ease of use. The Capsule API v2 is a REST/JSON service exposing parties (people and organisations), opportunities, projects, tasks, cases, users, and custom fields for integration with marketing, finance, and productivity tools. Authentication uses a Bearer token (personal access token or OAuth 2 access token) against the base URL https://api.capsulecrm.com/api/v2/.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/capsule-crm.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-07-12'
name: Capsule CRM
nav: Providers
network: true
overview: 'Capsule CRM publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Entries API, Opportunities API, Parties API, and 3 more. Tagged areas include CRM, Sales, Contacts, Pipeline Management, and Task.


  The Capsule CRM catalog on APIs.io includes 1 Spectral governance ruleset.


  Capsule CRM''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Capsule CRM API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: capsule-crm-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.46
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 56.8
    developer_ergonomics: 37.2
    discoverability: 70.0
    operational_transparency: 0.0
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/capsule-crm/capsule-crm-2026-06-20T173943.png
security:
- kind: authentication
  name: Capsule CRM Authentication
  slug: capsule-crm-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Capsule CRM Domain Security
  slug: capsule-crm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capsule-crm
tags:
- CRM
- Sales
- Contacts
- Pipeline Management
- Task
- Project
- Small Business
website: https://capsulecrm.com
---
