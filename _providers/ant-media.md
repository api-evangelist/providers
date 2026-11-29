---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 59
  human_in_the_loop: 7
  name: Ant Media Agentic Access
  operation_count: 130
  slug: ant-media-agentic-access
  summary_line: 130 operations · 59 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: The Ant Media Server REST API provides programmatic access to all streaming server management functions including stream management, broadcast configuration, recording control, token authentication, c
  name: Ant Media Server REST API
  slug: ant-media-server-rest-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Broadcasts API from Ant Media — 45 operation(s) for broadcasts.
  name: Ant Media Broadcasts API
  slug: ant-media-broadcasts-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Filters API from Ant Media — 7 operation(s) for filters.
  name: Ant Media Filters API
  slug: ant-media-filters-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Push Notification API from Ant Media — 3 operation(s) for push notification.
  name: Ant Media Push Notification API
  slug: ant-media-push-notification-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Version API from Ant Media — 1 operation(s) for version.
  name: Ant Media Version API
  slug: ant-media-version-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Vods API from Ant Media — 8 operation(s) for vods.
  name: Ant Media Vods API
  slug: ant-media-vods-api
- baseURL: https://{ant-media-server}:5443/rest/v2/
  baseurl_source: declared
  description: The cluster surface of the Ant Media Server management panel REST API — 9 operations for listing cluster nodes with offset/size paging, counting them, annotating a node with a note, and removing a nod
  name: Ant Media Cluster API
  slug: ant-media-cluster-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Admin Status API from Ant Media — 1 operation(s) for admin status.
  name: Ant Media Admin Status API
  slug: ant-media-admin-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Applications API from Ant Media — 6 operation(s) for applications.
  name: Ant Media Applications API
  slug: ant-media-applications-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Applications Info API from Ant Media — 1 operation(s) for applications info.
  name: Ant Media Applications Info API
  slug: ant-media-applications-info-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Authentication Status API from Ant Media — 1 operation(s) for authentication status.
  name: Ant Media Authentication Status API
  slug: ant-media-authentication-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Cluster Mode Status API from Ant Media — 1 operation(s) for cluster mode status.
  name: Ant Media Cluster Mode Status API
  slug: ant-media-cluster-mode-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Cpu Status API from Ant Media — 1 operation(s) for cpu status.
  name: Ant Media Cpu Status API
  slug: ant-media-cpu-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Enterprise Edition API from Ant Media — 1 operation(s) for enterprise edition.
  name: Ant Media Enterprise Edition API
  slug: ant-media-enterprise-edition-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The File System Status API from Ant Media — 1 operation(s) for file system status.
  name: Ant Media File System Status API
  slug: ant-media-file-system-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The First Login Status API from Ant Media — 1 operation(s) for first login status.
  name: Ant Media First Login Status API
  slug: ant-media-first-login-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Gpu Status API from Ant Media — 1 operation(s) for gpu status.
  name: Ant Media Gpu Status API
  slug: ant-media-gpu-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Heap Dump API from Ant Media — 1 operation(s) for heap dump.
  name: Ant Media Heap Dump API
  slug: ant-media-heap-dump-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Jvm Memory Status API from Ant Media — 1 operation(s) for jvm memory status.
  name: Ant Media Jvm Memory Status API
  slug: ant-media-jvm-memory-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Last Licence Status API from Ant Media — 1 operation(s) for last licence status.
  name: Ant Media Last Licence Status API
  slug: ant-media-last-licence-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Licence Status API from Ant Media — 1 operation(s) for licence status.
  name: Ant Media Licence Status API
  slug: ant-media-licence-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Live Clients Size API from Ant Media — 1 operation(s) for live clients size.
  name: Ant Media Live Clients Size API
  slug: ant-media-live-clients-size-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Liveness API from Ant Media — 1 operation(s) for liveness.
  name: Ant Media Liveness API
  slug: ant-media-liveness-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Log File API from Ant Media — 1 operation(s) for log file.
  name: Ant Media Log File API
  slug: ant-media-log-file-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Network Status API from Ant Media — 1 operation(s) for network status.
  name: Ant Media Network Status API
  slug: ant-media-network-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Server Settings API from Ant Media — 1 operation(s) for server settings.
  name: Ant Media Server Settings API
  slug: ant-media-server-settings-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Server Time API from Ant Media — 1 operation(s) for server time.
  name: Ant Media Server Time API
  slug: ant-media-server-time-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Shutdown Proper Status API from Ant Media — 1 operation(s) for shutdown proper status.
  name: Ant Media Shutdown Proper Status API
  slug: ant-media-shutdown-proper-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Shutdown Properly API from Ant Media — 1 operation(s) for shutdown properly.
  name: Ant Media Shutdown Properly API
  slug: ant-media-shutdown-properly-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Ssl Settings API from Ant Media — 1 operation(s) for ssl settings.
  name: Ant Media Ssl Settings API
  slug: ant-media-ssl-settings-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Support API from Ant Media — 1 operation(s) for support.
  name: Ant Media Support API
  slug: ant-media-support-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The System API from Ant Media — 1 operation(s) for system.
  name: Ant Media System API
  slug: ant-media-system-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The System Memory Status API from Ant Media — 1 operation(s) for system memory status.
  name: Ant Media System Memory Status API
  slug: ant-media-system-memory-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The System Resources API from Ant Media — 2 operation(s) for system resources.
  name: Ant Media System Resources API
  slug: ant-media-system-resources-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The System Status API from Ant Media — 1 operation(s) for system status.
  name: Ant Media System Status API
  slug: ant-media-system-status-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Thread Dump API from Ant Media — 1 operation(s) for thread dump.
  name: Ant Media Thread Dump API
  slug: ant-media-thread-dump-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Thread Dump Json API from Ant Media — 1 operation(s) for thread dump json.
  name: Ant Media Thread Dump Json API
  slug: ant-media-thread-dump-json-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Threads API from Ant Media — 1 operation(s) for threads.
  name: Ant Media Threads API
  slug: ant-media-threads-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The User List API from Ant Media — 1 operation(s) for user list.
  name: Ant Media User List API
  slug: ant-media-user-list-api
- baseURL: https://{ant-media-server}:5443/{application}/rest/v2/
  baseurl_source: declared
  description: The Users API from Ant Media — 7 operation(s) for users.
  name: Ant Media Users API
  slug: ant-media-users-api
artifact_total: 73
asyncapis:
- description: ''
  name: Ant Media Webhooks
  slug: ant-media-webhooks
collections:
- collection_type: open
  name: Ant Media Server REST API Reference Broadcasts API
  slug: open-ant-media-broadcasts-api
- collection_type: open
  name: Ant Media Server REST API Reference Broadcasts Filters API
  slug: open-ant-media-filters-api
- collection_type: open
  name: Ant Media Server REST API Reference Broadcasts Push Notification API
  slug: open-ant-media-push-notification-api
- collection_type: open
  name: Ant Media Server REST API Reference Broadcasts Version API
  slug: open-ant-media-version-api
- collection_type: open
  name: Ant Media Server REST API Reference Broadcasts Vods API
  slug: open-ant-media-vods-api
- collection_type: open
  name: Ant Media Server REST API Reference
  slug: open-ant-media
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ant-media/overview
- group: commercial
  href: https://artifacts.apis.io/ant-media/finops/ant-media-finops.yml
  title: ''
  type: FinOps
  url: finops/ant-media-finops.yml
- group: other
  href: https://artifacts.apis.io/ant-media/overlays/ant-media-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ant-media-management-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://antmedia.io/
- group: other
  href: https://artifacts.apis.io/ant-media/capabilities/ant-media-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ant-media-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ant-media/Ant-Media-Server/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ant-media/Ant-Media-Server/releases
- group: agent
  href: https://artifacts.apis.io/ant-media/agentic-access/ant-media-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ant-media-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ant-media/security/ant-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ant-media-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/antmedia
- group: start
  title: ''
  type: Portal
  url: https://antmedia.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.antmedia.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.antmedia.io/quick-start/
- group: commercial
  title: ''
  type: Pricing
  url: https://antmedia.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://antmedia.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ant-media
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ant-media/Ant-Media-Server
- group: operate
  title: ''
  type: Support
  url: https://antmedia.io/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antmedia.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antmedia.io/privacy-policy/
- group: docs
  title: Broadcast Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/ant-media/refs/heads/main/json-schema/ant-media-broadcast-schema.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/ant-media/refs/heads/main/vocabulary/ant-media-vocabulary.yaml
- group: agent
  title: ''
  type: LlmsText
  url: https://antmedia.io/llms.txt
- group: build
  href: https://artifacts.apis.io/ant-media/packages/ant-media-packages.yml
  title: ''
  type: Packages
  url: packages/ant-media-packages.yml
- group: build
  href: https://artifacts.apis.io/ant-media/packages/ant-media-packages.yml
  title: First-party Ant Media SDK packages
  type: SDKs
  url: packages/ant-media-packages.yml
- group: agent
  href: https://artifacts.apis.io/ant-media/llms/ant-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ant-media-llms.txt
- group: agent
  href: https://artifacts.apis.io/ant-media/mcp/ant-media-mcp.yml
  title: Derived candidate tool surface — Ant Media publishes no MCP server
  type: X-MCPServerCandidate
  url: mcp/ant-media-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ant-media/authentication/ant-media-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ant-media-authentication.yml
- group: design
  href: https://artifacts.apis.io/ant-media/conventions/ant-media-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ant-media-conventions.yml
- group: design
  href: https://artifacts.apis.io/ant-media/errors/ant-media-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ant-media-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ant-media/conformance/ant-media-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ant-media-conformance.yml
- group: design
  href: https://artifacts.apis.io/ant-media/lifecycle/ant-media-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ant-media-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.antmedia.io/status/home
- group: operate
  href: https://artifacts.apis.io/ant-media/changelog/ant-media-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ant-media-changelog.yml
- group: operate
  title: Product release notes
  type: ChangeLog
  url: https://github.com/ant-media/Ant-Media-Server/releases
- group: start
  href: https://artifacts.apis.io/ant-media/sandbox/ant-media-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ant-media-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ant-media/components/ant-media-components.yml
  title: ''
  type: Components
  url: components/ant-media-components.yml
- group: design
  href: https://artifacts.apis.io/ant-media/data-model/ant-media-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ant-media-data-model.yml
- group: design
  href: https://artifacts.apis.io/ant-media/asyncapi/ant-media-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ant-media-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ant-media/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ant-media/plans/ant-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ant-media-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ant-media/rate-limits/ant-media-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ant-media-rate-limits.yml
- group: docs
  title: ''
  type: APIReference
  url: https://antmedia.io/rest/
- group: start
  title: ''
  type: SignUp
  url: https://antmedia.io/ant-media-free-trial/
- group: operate
  title: ''
  type: HelpCenter
  url: https://antmedia.io/frequently-asked-questions/
- group: commercial
  href: https://artifacts.apis.io/ant-media/terms/ant-media-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ant-media-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ant-media/privacy/ant-media-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ant-media-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/ant-media/ai-preferences/ant-media-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ant-media-ai-preferences.yml
created: '2025-03-01'
description: Ant Media Server is a scalable, open-source media server for ultra-low latency live streaming and WebRTC-based video applications. It supports WebRTC, RTMP, RTSP, SRT, HLS, and CMAF protocols, enabling developers to build real-time video applications with sub-second latency. Available in Community (open-source) and Enterprise editions with adaptive bitrate streaming, cloud auto-scaling, video recording, and REST API management.
examples:
- key_count: 19
  name: Ant Media Broadcast Example
  slug: ant-media-broadcast-example
features:
- description: Achieve sub-500ms latency with WebRTC-based publish and play, enabling real-time interactive video applications like auctions, gaming, and telehealth.
  name: Ultra-Low Latency WebRTC Streaming
- description: Ingest and deliver streams via RTMP, RTSP, SRT, WebRTC, HLS, CMAF, and LL-HLS, supporting a wide range of encoders and players.
  name: Multi-Protocol Support
- description: Automatically transcode streams to multiple bitrate/resolution ladders and deliver the optimal quality based on viewer bandwidth.
  name: Adaptive Bitrate Streaming
- description: Record live streams to MP4 or HLS on local disk or cloud storage, creating video-on-demand assets from live broadcasts automatically.
  name: Video Recording and VoD
- description: Deploy Ant Media Server in horizontal cluster mode with auto-scaling on AWS, Azure, GCP, and Alibaba Cloud for high-concurrency events.
  name: Cluster and Auto-Scaling
- description: Full programmatic control of streams, broadcasts, conferences, and server settings via a comprehensive REST API.
  name: REST API Management
finops:
- has_sources: true
  method: derived
  name: Ant Media Finops
  primary_unit: hour
  service_category: ''
  slug: ant-media-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ant-media.png
json_schemas:
- name: Broadcast
  property_count: 21
  slug: ant-media-broadcast
json_structures:
- name: Ant Media Broadcast Structure
  property_count: 21
  slug: ant-media-broadcast-structure
jsonld:
- class_count: 3
  name: Ant Media Context
  property_count: 14
  slug: ant-media-context
layout: provider
modified: '2026-09-02'
name: Ant Media
nav: Providers
network: true
overview: 'Ant Media publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Broadcasts API, Filters API, Push Notification API, and 37 more. Tagged areas include Broadcasting, Live Streaming, Media, Streaming, and Video.


  The Ant Media catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ant Media''s developer surface includes developer portal, documentation, getting-started guide, pricing, engineering blog, support, authentication, and 41 more developer resources.'
plans:
- name: Ant Media Plans Pricing
  plan_count: 7
  slug: ant-media-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Ant Media Rate Limits
  slug: ant-media-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ant Media — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ant-media-jsonschema-spectral-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.3
  coverage:
    artifact_dirs: 44
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 28.0
    contract_quality: 49.2
    developer_ergonomics: 74.4
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 89.7
      total: 39
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ant-media/ant-media-2026-06-20T172022.png
security:
- kind: authentication
  name: Ant Media Authentication
  slug: ant-media-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Ant Media Domain Security
  slug: ant-media-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: ant-media-manage-applications-and-server
  slug: ant-media-manage-applications-and-server
- name: ant-media-publish-a-live-stream
  slug: ant-media-publish-a-live-stream
- name: ant-media-receive-stream-events
  slug: ant-media-receive-stream-events
- name: ant-media-secure-a-stream-with-tokens
  slug: ant-media-secure-a-stream-with-tokens
slug: ant-media
tags:
- Broadcasting
- Live Streaming
- Media
- Streaming
- Video
- WebRTC
use_cases:
- description: Enable HIPAA-compliant real-time video consultations between patients and healthcare providers with sub-second latency.
  name: Telehealth and Remote Consultations
- description: Power interactive live shopping experiences and real-time bidding platforms with low-latency video and chat.
  name: Live E-Commerce and Auctions
- description: Deliver interactive live lectures, webinars, and virtual classrooms with two-way video and screen sharing.
  name: E-Learning and Virtual Classrooms
- description: Broadcast gaming sessions and esports events with RTMP ingest from OBS and HLS/WebRTC delivery to viewers at scale.
  name: Gaming and Esports Broadcasting
- description: Ingest RTSP streams from IP cameras and provide browser-based WebRTC viewing with recording and motion detection.
  name: Video Surveillance
website: https://antmedia.io/
---
