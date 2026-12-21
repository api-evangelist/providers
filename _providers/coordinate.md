---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Discussion entries on projects, tasks, and goals.
  name: Coordinate Comments API
  slug: coordinate-comments-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Cross-entity bulk export firehose.
  name: Coordinate Entity API
  slug: coordinate-entity-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Project goals / milestones with target dates.
  name: Coordinate Goals API
  slug: coordinate-goals-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Task groups (internally "Milestone").
  name: Coordinate Groups API
  slug: coordinate-groups-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Customer organizations linking projects and stakeholders.
  name: Coordinate Organizations API
  slug: coordinate-organizations-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Read-only progress reports on a project.
  name: Coordinate Progress Reports API
  slug: coordinate-progress-reports-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Rich-text pages attached to a project.
  name: Coordinate Project Pages API
  slug: coordinate-project-pages-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Client projects (internally "Customer").
  name: Coordinate Projects API
  slug: coordinate-projects-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Client-side collaborators on a project.
  name: Coordinate Stakeholders API
  slug: coordinate-stakeholders-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Per-vendor JSON scratch storage.
  name: Coordinate Storage API
  slug: coordinate-storage-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Tasks within a project.
  name: Coordinate Tasks API
  slug: coordinate-tasks-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Vendor users.
  name: Coordinate Users API
  slug: coordinate-users-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: Webhook subscription management.
  name: Coordinate Webhooks API
  slug: coordinate-webhooks-api
- baseURL: https://app.coordinatehq.com/api/v1
  baseurl_source: declared
  description: The Coordinate REST API API from Coordinate — 0 operation(s) for coordinate rest api.
  name: Coordinate REST API
  slug: coordinate-coordinate-rest-api-api
artifact_total: 35
asyncapis:
- description: ''
  name: Coordinate Webhooks
  slug: coordinate-webhooks
collections:
- collection_type: open
  name: Coordinate REST Comments API
  slug: open-coordinate-comments-api
- collection_type: open
  name: Coordinate REST Comments Entity API
  slug: open-coordinate-entity-api
- collection_type: open
  name: Coordinate REST Comments Goals API
  slug: open-coordinate-goals-api
- collection_type: open
  name: Coordinate REST Comments Groups API
  slug: open-coordinate-groups-api
- collection_type: open
  name: Coordinate REST Comments Organizations API
  slug: open-coordinate-organizations-api
- collection_type: open
  name: Coordinate REST Comments Progress Reports API
  slug: open-coordinate-progress-reports-api
- collection_type: open
  name: Coordinate REST Comments Project Pages API
  slug: open-coordinate-project-pages-api
- collection_type: open
  name: Coordinate REST Comments Projects API
  slug: open-coordinate-projects-api
- collection_type: open
  name: Coordinate REST Comments Stakeholders API
  slug: open-coordinate-stakeholders-api
- collection_type: open
  name: Coordinate REST Comments Storage API
  slug: open-coordinate-storage-api
- collection_type: open
  name: Coordinate REST Comments Tasks API
  slug: open-coordinate-tasks-api
- collection_type: open
  name: Coordinate REST Comments Users API
  slug: open-coordinate-users-api
- collection_type: open
  name: Coordinate REST Comments Webhooks API
  slug: open-coordinate-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/coordinate/plans/coordinate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coordinate-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/coordinate/capabilities/coordinate-capability-edges.yml
  title: Coordinate Business Capability Map
  type: CapabilityMap
  url: capabilities/coordinate-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://coordinatehq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.coordinatehq.com/static/API_Documentation.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.coordinatehq.com/library/integrating-with-coordinate
- group: docs
  title: ''
  type: APIReference
  url: https://app.coordinatehq.com/static/API_Documentation.html
- group: operate
  title: ''
  type: Support
  url: https://coordinatehqhelp.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.coordinatehq.com/library
- group: commercial
  title: ''
  type: Pricing
  url: https://coordinatehq.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.coordinatehq.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.coordinatehq.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coordinatehq.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coordinatehq.com/legal/privacy-policy
- group: docs
  href: https://artifacts.apis.io/coordinate/openapi/_original/coordinate-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/coordinate-openapi.yml
- group: auth
  href: https://artifacts.apis.io/coordinate/authentication/coordinate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coordinate-authentication.yml
- group: design
  href: https://artifacts.apis.io/coordinate/conventions/coordinate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coordinate-conventions.yml
- group: design
  href: https://artifacts.apis.io/coordinate/errors/coordinate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coordinate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coordinate/lifecycle/coordinate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coordinate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coordinate/data-model/coordinate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coordinate-data-model.yml
- group: design
  href: https://artifacts.apis.io/coordinate/conformance/coordinate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coordinate-conformance.yml
- group: design
  href: https://artifacts.apis.io/coordinate/asyncapi/coordinate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coordinate-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/coordinate/mcp/coordinate-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coordinate-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coordinate/llms/coordinate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coordinate-llms.txt
- group: other
  href: https://artifacts.apis.io/coordinate/overlays/coordinate-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coordinate-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coordinate/well-known/coordinate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coordinate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coordinate/security/coordinate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coordinate-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coordinate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/coordinate/terms/coordinate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coordinate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coordinate/privacy/coordinate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coordinate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coordinate/eligibility/coordinate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coordinate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coordinate/ai-preferences/coordinate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coordinate-ai-preferences.yml
created: '2026-07-17'
description: Coordinate (CoordinateHQ) is a client project-execution platform and branded client portal for client-facing businesses — agencies, professional services, and B2B onboarding teams. It turns repeatable workflows into automated, interactive projects with tasks, task groups, goals, progress reports, forms, eSignatures, time tracking, and in-project chat, while giving each client a simple password-free portal. Coordinate exposes a REST API (base https://app.coordinatehq.com/api/v1) for creating and syncing projects, tasks, groups, stakeholders, goals, comments, and organizations, an /entity export firehose for bulk sync, and a webhook API for real-time create/update events, alongside bi-directional Zapier integrations. This profile was enriched by the API Evangelist pipeline from Coordinate's published API reference.
finops:
- has_sources: true
  method: derived
  name: Coordinate Finops
  primary_unit: internal user
  service_category: ''
  slug: coordinate-finops
  template: false
image: https://cdn.prod.website-files.com/639cbe2ae16424db11366965/68c4925a9be35099761c7e7a_coordinatehq-opengraph-sept-2025.jpg
layout: provider
modified: '2026-09-16'
name: Coordinate
nav: Providers
network: true
overview: 'Coordinate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Comments API, Entity API, Goals API, and 11 more. Tagged areas include Company, Enterprise Saas, Project Management, Client Portal, and Client Onboarding.


  The Coordinate catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coordinate''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 24 more developer resources.'
plans:
- name: Coordinate Plans Pricing
  plan_count: 6
  slug: coordinate-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Coordinate API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 5
  slug: coordinate-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.17
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 58.2
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 50.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coordinate/coordinate-2026-07-25T210404.png
security:
- kind: authentication
  name: Coordinate Authentication
  slug: coordinate-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Coordinate Domain Security
  slug: coordinate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Onboard a client project
  slug: coordinate-onboard-client-project
- name: Sync activity and track task progress
  slug: coordinate-sync-and-track
slug: coordinate
tags:
- Company
- Enterprise Saas
- Project Management
- Client Portal
- Client Onboarding
- Professional Services
- Workflow Automation
- Collaboration
- Webhook
website: https://coordinatehq.com/
---
