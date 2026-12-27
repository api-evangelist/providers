---
access_model:
  confidence: high
  label: Retired - public platform shut down 2026-01-31
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - lifecycle
  - dns-probe
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Ready Player Me Agentic Access
  operation_count: 23
  slug: ready-player-me-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 3
apis:
- baseURL: https://api.readyplayer.me/
  baseurl_source: declared
  description: Create, retrieve, update, and delete Ready Player Me cross-platform avatars. Includes template-based creation, asset equipping, draft management, color palette discovery, and binary glTF (.glb) plus 2
  name: Ready Player Me Avatars API
  slug: ready-player-me-avatars-api
- baseURL: https://api.readyplayer.me/
  baseurl_source: declared
  description: Discover and retrieve avatar wearable assets — hair, outfits, headwear, glasses, facewear, footwear, beards, costumes, and custom assets — scoped to an application and optionally filtered to those vie
  name: Ready Player Me Assets API
  slug: ready-player-me-assets-api
- baseURL: https://api.readyplayer.me/
  baseurl_source: declared
  description: Anonymous user creation, email-code login, token refresh, and avatar access tokens used by the Ready Player Me Avatar Creator and SDKs. Authentication runs through each application's per-studio subdom
  name: Ready Player Me Auth API
  slug: ready-player-me-auth-api
artifact_total: 26
collections:
- collection_type: open
  name: Ready Player Me Assets API
  slug: open-ready-player-me-assets-api
- collection_type: open
  name: Ready Player Me Assets Auth API
  slug: open-ready-player-me-auth-api
- collection_type: open
  name: Ready Player Me Assets Avatars API
  slug: open-ready-player-me-avatars-api
common:
- group: company
  title: ''
  type: Website
  url: https://readyplayer.me
- group: design
  href: https://artifacts.apis.io/ready-player-me/rules/ready-player-me-rules.yml
  title: ''
  type: Spectral
  url: rules/ready-player-me-rules.yml
- group: design
  href: https://artifacts.apis.io/ready-player-me/rules/ready-player-me-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ready-player-me-jsonschema-spectral-rules.yml
- group: operate
  href: https://artifacts.apis.io/ready-player-me/lifecycle/ready-player-me-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ready-player-me-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/ready-player-me/hosts/ready-player-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ready-player-me-hosts.yml
- group: build
  href: https://artifacts.apis.io/ready-player-me/integrations/ready-player-me-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ready-player-me-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/ready-player-me/agentic-access/ready-player-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ready-player-me-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ready-player-me/authentication/ready-player-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ready-player-me-authentication.yml
- group: build
  title: Ready Player Me GitHub
  type: GitHubOrganization
  url: https://github.com/readyplayerme
- group: company
  title: Ready Player Me LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/ready-player-me/
- group: company
  title: Ready Player Me Twitter
  type: Twitter
  url: https://twitter.com/readyplayerme
- group: learn
  title: Ready Player Me YouTube
  type: YouTube
  url: https://www.youtube.com/@readyplayerme
- group: operate
  title: Ready Player Me Discord
  type: Discord
  url: https://discord.com/invite/readyplayerme
- group: operate
  title: Ready Player Me Support
  type: Support
  url: mailto:support@readyplayer.me
- group: build
  title: Unity SDK Core
  type: SDKs
  url: https://github.com/readyplayerme/rpm-unity-sdk-core
- group: build
  title: Unreal SDK
  type: SDKs
  url: https://github.com/readyplayerme/rpm-unreal-sdk
- group: build
  title: Visage Web SDK
  type: SDKs
  url: https://github.com/readyplayerme/visage
- group: build
  title: React Avatar Creator
  type: SDKs
  url: https://github.com/readyplayerme/rpm-react-avatar-creator
- group: build
  title: iOS Swift Example
  type: SDKs
  url: https://github.com/readyplayerme/Example-iOS-Swift
- group: build
  title: Android Kotlin Example
  type: SDKs
  url: https://github.com/readyplayerme/Example-Android-Kotlin
- group: build
  title: React Native Example
  type: SDKs
  url: https://github.com/readyplayerme/Example-React-Native
- group: docs
  title: Content Validation Schemas
  type: JSONSchema
  url: https://github.com/readyplayerme/content-validation-schemas
- group: build
  title: Animation Library
  type: Tools
  url: https://github.com/readyplayerme/animation-library
- group: commercial
  href: https://artifacts.apis.io/ready-player-me/plans/ready-player-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ready-player-me-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ready-player-me/rate-limits/ready-player-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ready-player-me-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ready-player-me/finops/ready-player-me-finops.yml
  title: ''
  type: FinOps
  url: finops/ready-player-me-finops.yml
- group: design
  href: https://artifacts.apis.io/ready-player-me/vocabulary/ready-player-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ready-player-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ready-player-me/json-ld/ready-player-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ready-player-me-context.jsonld
- group: build
  href: https://artifacts.apis.io/ready-player-me/packages/ready-player-me-packages.yml
  title: Ready Player Me Packages + SDK currency
  type: Packages
  url: packages/ready-player-me-packages.yml
- group: build
  href: https://artifacts.apis.io/ready-player-me/packages/ready-player-me-packages.yml
  title: Ready Player Me SDK inventory
  type: SDKs
  url: packages/ready-player-me-packages.yml
- group: design
  href: https://artifacts.apis.io/ready-player-me/components/ready-player-me-components.yml
  title: Embeddable Avatar Creator + web renderer
  type: Components
  url: components/ready-player-me-components.yml
- group: design
  href: https://artifacts.apis.io/ready-player-me/lifecycle/ready-player-me-lifecycle.yml
  title: Platform retirement, acquisition + versioning
  type: Lifecycle
  url: lifecycle/ready-player-me-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ready-player-me/conventions/ready-player-me-conventions.yml
  title: Runtime semantics + reversibility
  type: Conventions
  url: conventions/ready-player-me-conventions.yml
- group: design
  href: https://artifacts.apis.io/ready-player-me/data-model/ready-player-me-data-model.yml
  title: Entity graph
  type: DataModel
  url: data-model/ready-player-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/ready-player-me/conformance/ready-player-me-conformance.yml
  title: Generated llms.txt
  type: Conformance
  url: conformance/ready-player-me-conformance.yml
coverage:
  checked: '2026-12-12'
  detail: Ready Player Me shut down its avatar platform and developer services after Netflix acquired the company; readyplayer.me, docs.readyplayer.me and api.readyplayer.me no longer resolve in DNS.
  evidence:
  - note: DNS does not resolve
    status: 0
    url: https://readyplayer.me
  - note: DNS does not resolve
    status: 0
    url: https://docs.readyplayer.me
  - note: DNS does not resolve
    status: 0
    url: https://api.readyplayer.me/openapi.json
  reason: defunct
  state: none
created: '2026-05-25'
description: 'Ready Player Me was a cross-game avatar platform: a hosted Avatar Creator plus REST APIs that produced interoperable 3D character avatars as binary glTF (.glb) and 2D PNG renders for Unity, Unreal, web, iOS and Android. The Avatars, Assets and Auth APIs covered draft/save avatar creation, template-based creation, wearable-asset equipping and discovery, colour palettes, render precompilation and anonymous/email-code user authentication, all scoped to a studio application via an X-APP-ID header. Netflix acquired the company in December 2025 and the public platform - Avatar Creator, PlayerZero and the developer APIs at api.readyplayer.me - was shut down on 31 January 2026. As of 26 August 2026 readyplayer.me publishes MX and TXT records but no A record, and api.readyplayer.me, docs.readyplayer.me and studio.readyplayer.me are NXDOMAIN, so every first-party developer surface is gone. Avatars already exported as .glb files still load in any glTF 2.0 engine; the readyplayerme GitHub
  organization and two npm packages remain public.'
examples:
- key_count: 2
  name: Ready Player Me Asset Example
  slug: ready-player-me-asset-example
- key_count: 8
  name: Ready Player Me Avatar Example
  slug: ready-player-me-avatar-example
finops:
- has_sources: true
  method: generated
  name: Ready Player Me Finops
  primary_unit: ''
  service_category: ''
  slug: ready-player-me-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ready-player-me.png
json_schemas:
- name: AssetList
  property_count: 2
  slug: ready-player-me-asset-list
- name: Ready Player Me Asset
  property_count: 8
  slug: ready-player-me-asset
- name: AuthTokens
  property_count: 2
  slug: ready-player-me-auth-tokens
- name: AvatarCreateRequest
  property_count: 1
  slug: ready-player-me-avatar-create-request
- name: Ready Player Me Avatar
  property_count: 8
  slug: ready-player-me-avatar
- name: AvatarTemplate
  property_count: 3
  slug: ready-player-me-avatar-template
- name: AvatarUpdateRequest
  property_count: 1
  slug: ready-player-me-avatar-update-request
- name: ColorPalette
  property_count: 1
  slug: ready-player-me-color-palette
- name: User
  property_count: 4
  slug: ready-player-me-user
json_structures:
- name: Ready Player Me Avatar Structure
  property_count: 0
  slug: ready-player-me-avatar-structure
jsonld:
- class_count: 13
  name: Ready Player Me Context
  property_count: 8
  slug: ready-player-me-context
layout: provider
modified: '2026-09-16'
name: Ready Player Me
nav: Providers
network: true
overview: 'Ready Player Me is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Avatars API, Assets API, and Auth API. Tagged areas include Avatars, 3D, Gaming, Virtual Reality, and Augmented Reality.


  The Ready Player Me catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ready Player Me''s developer surface includes authentication, YouTube channel, support, tooling, and 31 more developer resources.'
plans:
- name: Ready Player Me Plans Pricing
  plan_count: 3
  slug: ready-player-me-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Ready Player Me Rate Limits
  slug: ready-player-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ready Player Me — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ready-player-me-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Ready Player Me API Rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 6
  slug: ready-player-me-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 33
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ready Player Me Authentication
  slug: ready-player-me-authentication
  summary_line: apiKey · 1 scheme
slug: ready-player-me
tags:
- Avatars
- 3D
- Gaming
- Virtual Reality
- Augmented Reality
- Metaverse
- glTF
- Cross-Platform
- Unity
- Unreal
- Web
- Mobile
- Defunct
website: https://readyplayer.me
---
