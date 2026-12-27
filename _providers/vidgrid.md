---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: VidGrid Agentic Access
  operation_count: 15
  slug: vidgrid-agentic-access
  summary_line: 15 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.vidgrid.com/ContentManagement
  baseurl_source: declared
  description: The Caption API allows you to request and manage closed captioning on your Videos.
  name: VidGrid Caption API
  slug: vidgrid-caption-api
- baseURL: https://api.vidgrid.com/ContentManagement
  baseurl_source: declared
  description: The Folder API allows you to interact with folders on your VidGrid account.
  name: VidGrid Folder API
  slug: vidgrid-folder-api
- baseURL: https://api.vidgrid.com/ContentManagement
  baseurl_source: declared
  description: The Search API allows you to search for videos.
  name: VidGrid Search API
  slug: vidgrid-search-api
- baseURL: https://api.vidgrid.com/ContentManagement
  baseurl_source: declared
  description: The Video Creation Token API allows you to request a token that can be used to record or upload videos into your VidGrid account.
  name: VidGrid Token API
  slug: vidgrid-token-api
- baseURL: https://api.vidgrid.com/ContentManagement
  baseurl_source: declared
  description: The User API allows you to interact with users on your VidGrid account.
  name: VidGrid User API
  slug: vidgrid-user-api
- baseURL: https://api.vidgrid.com/ContentManagement
  baseurl_source: declared
  description: The Video API allows you to interact with videos on your VidGrid account.
  name: VidGrid Video API
  slug: vidgrid-video-api
- baseURL: https://api.vidgrid.com/ContentManagement
  baseurl_source: declared
  description: The Webhook API allows you to trigger webhook events.
  name: VidGrid Webhooks API
  slug: vidgrid-webhooks-api
artifact_total: 23
asyncapis:
- description: ''
  name: Vidgrid Webhooks
  slug: vidgrid-webhooks
collections:
- collection_type: open
  name: VidGrid API Reference Caption API
  slug: open-vidgrid-caption-api
- collection_type: open
  name: VidGrid API Reference Caption Folder API
  slug: open-vidgrid-folder-api
- collection_type: open
  name: VidGrid API Reference Caption Search API
  slug: open-vidgrid-search-api
- collection_type: open
  name: VidGrid API Reference Caption Token API
  slug: open-vidgrid-token-api
- collection_type: open
  name: VidGrid API Reference Caption User API
  slug: open-vidgrid-user-api
- collection_type: open
  name: VidGrid API Reference Caption Video API
  slug: open-vidgrid-video-api
- collection_type: open
  name: VidGrid API Reference Caption Webhooks API
  slug: open-vidgrid-webhooks-api
common:
- group: other
  title: Paylocity
  type: ParentCompany
  url: https://apis.io/providers/paylocity/
- group: other
  href: https://artifacts.apis.io/vidgrid/overlays/vidgrid-content-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vidgrid-content-management-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://vidgrid.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vidgrid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vidgrid.com/docs/v2/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.vidgrid.com/docs/v2/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.vidgrid.com/en/articles/2554249-api-docs-for-developers
- group: operate
  title: ''
  type: Support
  url: https://help.vidgrid.com/
- group: start
  title: ''
  type: Login
  url: https://app.vidgrid.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ilosvideos
- group: agent
  href: https://artifacts.apis.io/vidgrid/agentic-access/vidgrid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vidgrid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vidgrid/authentication/vidgrid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidgrid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vidgrid/security/vidgrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidgrid-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vidgrid/well-known/vidgrid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidgrid-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vidgrid/llms/vidgrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidgrid-llms.txt
- group: agent
  href: https://artifacts.apis.io/vidgrid/mcp/vidgrid-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vidgrid-mcp.yml
- group: design
  href: https://artifacts.apis.io/vidgrid/conventions/vidgrid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vidgrid-conventions.yml
- group: operate
  href: https://artifacts.apis.io/vidgrid/rate-limits/vidgrid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vidgrid-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/vidgrid/errors/vidgrid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vidgrid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vidgrid/lifecycle/vidgrid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vidgrid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vidgrid/conformance/vidgrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidgrid-conformance.yml
- group: design
  href: https://artifacts.apis.io/vidgrid/asyncapi/vidgrid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vidgrid-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vidgrid/components/vidgrid-components.yml
  title: ''
  type: Components
  url: components/vidgrid-components.yml
- group: design
  href: https://artifacts.apis.io/vidgrid/data-model/vidgrid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidgrid-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vidgrid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: VidGrid is an enterprise video platform for recording, hosting, captioning, and sharing interactive video, acquired by Paylocity and now branded VidGrid by Paylocity. Its Content Management API v2 is a JSON REST API for managing videos, captions, folders, users, and search on an account, plus record/upload tokens that launch the embeddable screen recorder and uploader, with webhook events for video and caption processing. API keys are Enterprise-restricted after a 14-day trial.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vidgrid.png
layout: provider
modified: '2026-07-21'
name: VidGrid
nav: Providers
network: true
overview: 'VidGrid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Caption API, Folder API, Search API, and 4 more. Tagged areas include Video, Screen Recording, Captions, Video Hosting, and Webhook.


  The VidGrid catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VidGrid''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 20 more developer resources.'
random_paper: 25
rate_limits:
- limit_count: 1
  name: VidGrid Rate Limits
  slug: vidgrid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: VidGrid API Rules
  rule_count: 73
  severity_counts:
    error: 71
    hint: 0
    info: 1
    warn: 1
  slug: vidgrid-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 18.8
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.35
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 61.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vidgrid/vidgrid-2026-08-17T082745.png
security:
- kind: authentication
  name: VidGrid Authentication
  slug: vidgrid-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: VidGrid Domain Security
  slug: vidgrid-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: Retrieve, update, and delete videos
  slug: vidgrid-manage-videos
  url: https://artifacts.apis.io/vidgrid/skills/vidgrid-manage-videos.md
- name: Record or upload a video via an API token
  slug: vidgrid-record-or-upload-via-token
  url: https://artifacts.apis.io/vidgrid/skills/vidgrid-record-or-upload-via-token.md
- name: Request and retrieve captions for a video
  slug: vidgrid-request-captions
  url: https://artifacts.apis.io/vidgrid/skills/vidgrid-request-captions.md
slug: vidgrid
tags:
- Video
- Screen Recording
- Captions
- Video Hosting
- Webhook
- Training
- Human Resources
website: https://vidgrid.com/
---
