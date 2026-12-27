---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 13.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: GraphQL operations for managing screens - pair and depair devices (pairScreen, depairScreen), list and search screens (allScreens, screen, screenByDeviceId, searchScreen), organize screen groups, assi
  name: ScreenCloud Studio Screens API
  slug: screencloud-studio-screens-api
- description: GraphQL operations for building and maintaining playlists - the ordered sequences of content shown on screens. Create, update, and delete playlists (createPlaylist, updatePlaylist, deletePlaylist), ad
  name: ScreenCloud Studio Playlists API
  slug: screencloud-studio-playlists-api
- description: GraphQL operations for uploading and organizing the media library - images, videos, and documents. Create and manage files (createFile, updateFileById, deleteFileById) and folders (createFolder, folde
  name: ScreenCloud Studio Media and Files API
  slug: screencloud-studio-media-files-api
- description: GraphQL operations for channels - the multi-zone layouts that compose playlists, apps, and media into a single screen experience - and for casting. Create, update, publish, and duplicate channels (cre
  name: ScreenCloud Studio Channels and Casts API
  slug: screencloud-studio-channels-casts-api
- description: GraphQL operations for signage apps and their instances - list the app catalog and categories (allApps, allAppCategories, appBySlug), create and configure app instances (createAppInstance, updateAppIn
  name: ScreenCloud Studio Apps API
  slug: screencloud-studio-apps-api
- description: GraphQL operations for proof-of-play and engagement reporting - fetch and export what played on which screen and when (getPlaybackLogs, exportPlaybackLogs), query logs and screen content histories (al
  name: ScreenCloud Studio Playback Logs API
  slug: screencloud-studio-playback-logs-api
artifact_total: 13
collections:
- collection_type: open
  name: ScreenCloud Studio API (GraphQL)
  slug: open-screencloud
common:
- group: auth
  href: https://artifacts.apis.io/screencloud/security/screencloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/screencloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/screencloud/security/screencloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screencloud-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/screencloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/screencloud
- group: company
  title: ''
  type: Website
  url: https://screencloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.screencloud.com/
- group: start
  title: ''
  type: SignUp
  url: https://studio.screencloud.com
- group: commercial
  href: https://artifacts.apis.io/screencloud/plans/screencloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screencloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/screencloud/rate-limits/screencloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/screencloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/screencloud/finops/screencloud-finops.yml
  title: ''
  type: FinOps
  url: finops/screencloud-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://screencloud.com/blog
- group: other
  href: https://artifacts.apis.io/screencloud/compliance/screencloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/screencloud-compliance.yml
created: '2026-07-05'
description: ScreenCloud is a cloud digital signage platform that turns any screen into a managed display for content, dashboards, and apps. Its developer surface is the ScreenCloud Studio API - a single public GraphQL endpoint (bearer-token authenticated, region-specific, copied from the DEVELOPER tab in Studio) that lets you automate anything you can do in Studio by hand - pairing and managing screens, building playlists and channels, uploading media and files, casting content, installing and configuring signage apps, and exporting playback logs and QR metrics. ScreenCloud also runs a Developer Platform / App framework for building custom HTML/JavaScript signage apps that can be published (with approval) to the App Store. There is no documented public WebSocket API - the Studio API is request/response GraphQL over HTTPS.
finops:
- has_sources: true
  method: generated
  name: ScreenCloud Finops
  primary_unit: ''
  service_category: Digital Signage and Content Management
  slug: screencloud-finops
  template: false
graphqls:
- description: ScreenCloud is a cloud digital signage platform. Its documented public developer
  name: ScreenCloud Studio API (GraphQL)
  slug: screencloud-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/screencloud.png
layout: provider
modified: '2026-07-05'
name: ScreenCloud
nav: Providers
network: true
overview: 'ScreenCloud is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Signage, Screens, Content Management, GraphQL, and Media.


  ScreenCloud''s developer surface includes documentation, signup flow, engineering blog, and 9 more developer resources.'
plans:
- name: ScreenCloud Plans Pricing
  plan_count: 3
  slug: screencloud-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: ScreenCloud Rate Limits
  slug: screencloud-rate-limits
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 28.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 30.2
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 27.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/screencloud/screencloud-2026-09-02T154608.png
security:
- kind: domain-security
  name: ScreenCloud Domain Security
  slug: screencloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ScreenCloud Trust Center
  slug: screencloud-trust-center
  summary_line: SOC 2, GDPR
slug: screencloud
tags:
- Digital Signage
- Screens
- Content Management
- GraphQL
- Media
- Playlists
- Displays
website: https://screencloud.com
---
