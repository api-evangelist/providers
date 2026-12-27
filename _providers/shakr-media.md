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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for programmatic, end-to-end video creation and automated delivery. OAuth 2.0 client-credentials + bearer auth. Resources: TemplateStyleVersion, Mapping, RenderSession.'
  name: Shakr Video API
  slug: shakr-video-api
- description: Embeddable, white-labeled drag-and-drop video editor for the browser (npm @shakrmedia/editor-sdk).
  name: Shakr Video Editor SDK
  slug: shakr-video-editor-sdk
artifact_total: 6
asyncapis:
- description: ''
  name: Shakr Media Webhooks
  slug: shakr-media-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://shakr.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.shakr.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.shakr.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.shakr.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.shakr.com/docs/quickstart/getting-server-token/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shakrmedia
- group: auth
  href: https://artifacts.apis.io/shakr-media/authentication/shakr-media-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shakr-media-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shakr-media/scopes/shakr-media-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shakr-media-scopes.yml
- group: design
  href: https://artifacts.apis.io/shakr-media/conventions/shakr-media-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shakr-media-conventions.yml
- group: design
  href: https://artifacts.apis.io/shakr-media/asyncapi/shakr-media-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shakr-media-webhooks.yml
- group: build
  href: https://artifacts.apis.io/shakr-media/packages/shakr-media-packages.yml
  title: ''
  type: Packages
  url: packages/shakr-media-packages.yml
- group: build
  href: https://artifacts.apis.io/shakr-media/packages/shakr-media-packages.yml
  title: ''
  type: SDKs
  url: packages/shakr-media-packages.yml
- group: design
  href: https://artifacts.apis.io/shakr-media/components/shakr-media-components.yml
  title: ''
  type: Components
  url: components/shakr-media-components.yml
- group: design
  href: https://artifacts.apis.io/shakr-media/data-model/shakr-media-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shakr-media-data-model.yml
- group: agent
  href: https://artifacts.apis.io/shakr-media/mcp/shakr-media-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shakr-media-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shakr-media/llms/shakr-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shakr-media-llms.txt
- group: design
  href: https://artifacts.apis.io/shakr-media/lifecycle/shakr-media-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shakr-media-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/shakr-media/well-known/shakr-media-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shakr-media-well-known.yml
- group: auth
  href: https://artifacts.apis.io/shakr-media/security/shakr-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shakr-media-domain-security.yml
created: '2026-07-17'
description: 'Shakr is a video creation platform that helps businesses produce and automate video at scale. The Shakr Video API (v2) offers programmatic end-to-end video production: create a versioned creative template (TemplateStyleVersion), map input content (text, images, video, audio, fonts) onto its editable spec, kick off a render session, and automatically deliver the finished video to destinations such as Amazon S3, Microsoft Azure Blob Storage, and Facebook Ad Accounts — with completion webhooks. The Shakr Video Editor SDK embeds a white-labeled drag-and-drop video editor directly inside a customer''s product. Authentication uses the OAuth 2.0 Client Credentials Grant with scoped bearer tokens. Shakr is a 500 Global portfolio company.'
image: https://avatars.githubusercontent.com/shakrmedia
layout: provider
modified: '2026-07-21'
name: Shakr Media
nav: Providers
network: true
overview: 'Shakr Media is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Video Creation, Video Editing, and Video API.


  The Shakr Media catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Shakr Media''s developer surface includes documentation, API reference, getting-started guide, authentication, and 15 more developer resources.'
random_paper: 14
scopes:
- name: Shakr Media Scopes
  scope_count: 6
  slug: shakr-media-scopes
  summary_line: 6 scopes
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 24.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 24.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shakr-media/shakr-media-2026-10-11T125748.png
security:
- kind: authentication
  name: Shakr Media Authentication
  slug: shakr-media-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Shakr Media Domain Security
  slug: shakr-media-domain-security
  summary_line: TLSv1.3
slug: shakr-media
tags:
- Company
- Video
- Video Creation
- Video Editing
- Video API
- Media
- SDK
- Automation
- Advertising
- White Label
website: https://shakr.com
---
