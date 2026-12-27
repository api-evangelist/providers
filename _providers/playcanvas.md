---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  description: Published applications and self-hostable app downloads.
  name: PlayCanvas Apps API
  phrasing_intents:
  - id: downloadApp
    intent: Package an app for self-hosting
    question: How do I package a PlayCanvas app so I can host it myself?
  - id: getPrimaryApp
    intent: Get a project's primary published app
    question: What is the primary published app of a project?
  - id: getProjectApps
    intent: List all published apps of a project
    question: Which apps has a project been published as?
  - id: getApp
    intent: Get a published app
    question: How do I look up a published app by its id?
  phrasing_ops: 4
  slug: playcanvas-apps-api
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  description: Project asset create/read/update/delete.
  name: PlayCanvas Assets API
  phrasing_intents:
  - id: createAsset
    intent: Create an asset in a project branch
    question: How do I upload a new script or shader into a project branch?
  - id: getAsset
    intent: Get an asset's details on a branch
    question: What are the details of a single asset on a branch?
  - id: updateAsset
    intent: Replace an asset's file
    question: How do I replace the file of an existing asset?
  - id: deleteAsset
    intent: Delete an asset from a branch
    question: How do I permanently delete an asset from a branch?
  - id: getAssetFile
    intent: Download a specific file variant of an asset
    question: How do I download a specific variant of an asset, like a texture file?
  - id: listAssets
    intent: List assets in a project branch
    question: Which assets exist in a project branch?
  phrasing_ops: 6
  slug: playcanvas-assets-api
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  description: Version-control branches.
  name: PlayCanvas Branches API
  phrasing_intents:
  - id: createBranch
    intent: Create a branch from a checkpoint
    question: How do I create a new branch from a specific checkpoint?
  - id: listBranches
    intent: List open branches of a project
    question: Which open branches exist in my project?
  phrasing_ops: 2
  slug: playcanvas-branches-api
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  description: Branch checkpoints (snapshots).
  name: PlayCanvas Checkpoints API
  phrasing_intents:
  - id: createCheckpoint
    intent: Create a branch snapshot
    question: How do I take a snapshot of a branch for version control?
  - id: getCheckpoint
    intent: Get a checkpoint
    question: How do I read the details of one checkpoint?
  - id: listCheckpoints
    intent: List a branch's checkpoints
    question: What checkpoints exist on a branch?
  phrasing_ops: 3
  slug: playcanvas-checkpoints-api
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  description: Asynchronous job polling.
  name: PlayCanvas Jobs API
  phrasing_intents:
  - id: getJob
    intent: Poll an asynchronous job
    question: How do I check whether an asynchronous job has finished?
  phrasing_ops: 1
  slug: playcanvas-jobs-api
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  description: Project-level operations.
  name: PlayCanvas Projects API
  phrasing_intents:
  - id: exportProject
    intent: Export a project as a ZIP
    question: How do I download my project as a ZIP file?
  phrasing_ops: 1
  slug: playcanvas-projects-api
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  description: Project scenes.
  name: PlayCanvas Scenes API
  phrasing_intents:
  - id: listScenes
    intent: List a project's scenes
    question: Which scenes exist in my PlayCanvas project?
  phrasing_ops: 1
  slug: playcanvas-scenes-api
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  description: SuperSplat Gaussian-splat publishing.
  name: PlayCanvas Splats API
  phrasing_intents:
  - id: getSplatSignedUrl
    intent: Get a signed URL to upload a splat file
    question: How do I upload a Gaussian splat file to SuperSplat?
  - id: publishSplat
    intent: Publish a splat to SuperSplat
    question: How do I publish an uploaded splat to the SuperSplat platform?
  phrasing_ops: 2
  slug: playcanvas-splats-api
- baseURL: https://playcanvas.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: Account rate-limit inspection.
  name: PlayCanvas Rate Limits API
  phrasing_intents:
  - id: getRateLimits
    intent: Get the account's rate-limit configuration
    question: What are my account's current rate limits?
  phrasing_ops: 1
  slug: playcanvas-rate-limits-api
artifact_total: 28
collections:
- collection_type: open
  name: PlayCanvas REST Apps API
  slug: open-playcanvas-apps-api
- collection_type: open
  name: PlayCanvas REST Apps Assets API
  slug: open-playcanvas-assets-api
- collection_type: open
  name: PlayCanvas REST Apps Branches API
  slug: open-playcanvas-branches-api
- collection_type: open
  name: PlayCanvas REST Apps Checkpoints API
  slug: open-playcanvas-checkpoints-api
- collection_type: open
  name: PlayCanvas REST Apps Jobs API
  slug: open-playcanvas-jobs-api
- collection_type: open
  name: PlayCanvas REST Apps Projects API
  slug: open-playcanvas-projects-api
- collection_type: open
  name: PlayCanvas REST Apps RateLimits API
  slug: open-playcanvas-ratelimits-api
- collection_type: open
  name: PlayCanvas REST Apps Scenes API
  slug: open-playcanvas-scenes-api
- collection_type: open
  name: PlayCanvas REST Apps Splats API
  slug: open-playcanvas-splats-api
common:
- group: commercial
  href: https://artifacts.apis.io/playcanvas/plans/playcanvas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playcanvas-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.playcanvas.com/rss.xml
- group: other
  href: https://artifacts.apis.io/playcanvas/overlays/playcanvas-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/playcanvas-rest-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://playcanvas.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.playcanvas.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.playcanvas.com/user-manual/
- group: docs
  title: ''
  type: APIReference
  url: https://api.playcanvas.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.playcanvas.com/user-manual/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://blog.playcanvas.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/playcanvas
- group: operate
  title: ''
  type: Support
  url: https://forum.playcanvas.com
- group: commercial
  title: ''
  type: Pricing
  url: https://playcanvas.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://login.playcanvas.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playcanvas.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playcanvas.com/privacy
- group: auth
  href: https://artifacts.apis.io/playcanvas/authentication/playcanvas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/playcanvas-authentication.yml
- group: auth
  href: https://artifacts.apis.io/playcanvas/security/playcanvas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playcanvas-domain-security.yml
- group: build
  href: https://artifacts.apis.io/playcanvas/packages/playcanvas-packages.yml
  title: ''
  type: Packages
  url: packages/playcanvas-packages.yml
- group: build
  href: https://artifacts.apis.io/playcanvas/packages/playcanvas-packages.yml
  title: ''
  type: SDKs
  url: packages/playcanvas-packages.yml
- group: design
  href: https://artifacts.apis.io/playcanvas/components/playcanvas-components.yml
  title: ''
  type: Components
  url: components/playcanvas-components.yml
- group: agent
  href: https://artifacts.apis.io/playcanvas/well-known/playcanvas-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/playcanvas-well-known.yml
- group: agent
  href: https://artifacts.apis.io/playcanvas/mcp/playcanvas-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/playcanvas-mcp.yml
- group: agent
  href: https://artifacts.apis.io/playcanvas/llms/playcanvas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playcanvas-llms.txt
- group: design
  href: https://artifacts.apis.io/playcanvas/conformance/playcanvas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/playcanvas-conformance.yml
- group: design
  href: https://artifacts.apis.io/playcanvas/lifecycle/playcanvas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/playcanvas-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/playcanvas/changelog/playcanvas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/playcanvas-changelog.yml
- group: operate
  href: https://artifacts.apis.io/playcanvas/rate-limits/playcanvas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/playcanvas-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/playcanvas/conventions/playcanvas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/playcanvas-conventions.yml
- group: design
  href: https://artifacts.apis.io/playcanvas/errors/playcanvas-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/playcanvas-problem-types.yml
- group: design
  href: https://artifacts.apis.io/playcanvas/data-model/playcanvas-data-model.yml
  title: ''
  type: DataModel
  url: data-model/playcanvas-data-model.yml
- group: agent
  href: https://artifacts.apis.io/playcanvas/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/playcanvas/terms/playcanvas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/playcanvas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/playcanvas/privacy/playcanvas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/playcanvas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/playcanvas/eligibility/playcanvas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/playcanvas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/playcanvas/ai-preferences/playcanvas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/playcanvas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/playcanvas/data-license/playcanvas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/playcanvas-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/playcanvas/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/playcanvas/director
created: '2026-07-17'
description: PlayCanvas is an open-source WebGL/WebGPU 3D engine and cloud platform for building games, product configurators, and interactive 3D experiences that run in any web browser. It offers a browser-based collaborative Editor, a standalone engine on npm/CDN, React components, and Web Components, plus the SuperSplat toolchain for Gaussian-splat capture and publishing. PlayCanvas exposes a REST API (beta) for automating the platform — managing project assets, version-control branches and checkpoints, listing scenes, exporting projects, downloading self-hostable apps, polling asynchronous jobs, and publishing splats — authenticated with Bearer access tokens over HTTPS.
finops:
- has_sources: true
  method: derived
  name: PlayCanvas Finops
  primary_unit: seat
  service_category: ''
  slug: playcanvas-finops
  template: false
image: https://playcanvas.com/static-assets/images/social/playcanvas.png
layout: provider
modified: '2026-10-06'
name: PlayCanvas
nav: Providers
network: true
overview: 'PlayCanvas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Apps API, Assets API, Branches API, and 6 more. Tagged areas include Company, 3D, Game Engine, WebGL, and WebGPU.


  The PlayCanvas catalog on APIs.io includes 1 Spectral governance ruleset.


  PlayCanvas'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 31 more developer resources.'
plans:
- name: PlayCanvas Plans Pricing
  plan_count: 3
  slug: playcanvas-plans-pricing
- name: PlayCanvas Price Estimates
  plan_count: 0
  slug: playcanvas-price-estimates
random_paper: 34
rate_limits:
- limit_count: 6
  name: PlayCanvas Rate Limits
  slug: playcanvas-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: PlayCanvas API Rules
  rule_count: 72
  severity_counts:
    error: 65
    hint: 0
    info: 3
    warn: 4
  slug: playcanvas-rules
score:
  band: strong
  composite: 60.1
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
    base: 60.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.08
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 60.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 60.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/playcanvas/playcanvas-2026-08-17T081259.png
security:
- kind: authentication
  name: PlayCanvas Authentication
  slug: playcanvas-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PlayCanvas Domain Security
  slug: playcanvas-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Branch and checkpoint a PlayCanvas project
  slug: playcanvas-branch-and-checkpoint
  url: https://artifacts.apis.io/playcanvas/skills/playcanvas-branch-and-checkpoint.md
- name: Export a project and download a self-hostable app
  slug: playcanvas-export-and-download
  url: https://artifacts.apis.io/playcanvas/skills/playcanvas-export-and-download.md
- name: Manage PlayCanvas project assets
  slug: playcanvas-manage-assets
  url: https://artifacts.apis.io/playcanvas/skills/playcanvas-manage-assets.md
slug: playcanvas
tags:
- Company
- 3D
- Game Engine
- WebGL
- WebGPU
- Graphics
- Developer Tools
- Gaussian Splatting
- Rendering
website: https://playcanvas.com
---
