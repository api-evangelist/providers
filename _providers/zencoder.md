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
  - sandbox
  - '{''url'': ''https://zencoder.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.brightcove.com/solutions/zencoder?utm_source=zencoder.com — a different registrable domain (zencoder.com -> brightcove.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Zencoder Agentic Access
  operation_count: 16
  slug: zencoder-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.zencoder.com/api/v2
  baseurl_source: declared
  description: Operations for managing accounts.
  name: Zencoder Accounts API
  phrasing_intents:
  - id: createAccount
    intent: Create a new account
    question: How do I sign up for a Zencoder account?
  - id: getAccountDetails
    intent: Get my account and billing status
    question: Is my account active or has it been suspended?
  - id: turnOnIntegration
    intent: Turn on integration (test) mode
    question: How do I put my account into test mode for integration testing?
  - id: turnOffIntegration
    intent: Turn off integration mode
    question: How do I switch my account out of test mode back to live?
  phrasing_ops: 4
  slug: zencoder-accounts-api
- baseURL: https://app.zencoder.com/api/v2
  baseurl_source: declared
  description: Operations for getting input details and progress.
  name: Zencoder Inputs API
  phrasing_intents:
  - id: getInputDetails
    intent: Get details of an input file
    question: What details are stored for a file I uploaded as a job input?
  - id: getInputProgress
    intent: Check progress of an input file
    question: How far along is my uploaded file in the processing pipeline?
  phrasing_ops: 2
  slug: zencoder-inputs-api
- baseURL: https://app.zencoder.com/api/v2
  baseurl_source: declared
  description: Operations for managing Zencoder encoding jobs.
  name: Zencoder Jobs API
  phrasing_intents:
  - id: createJob
    intent: Start an encoding job
    question: How do I start transcoding a video file?
  - id: getJobs
    intent: List encoding jobs
    question: What encoding jobs have I submitted?
  - id: getJob
    intent: Get an encoding job's details
    question: What are the details of one encoding job?
  - id: resubmitJob
    intent: Retry a failed encoding job
    question: How do I retry a job that failed with a transient error?
  - id: getJobProgress
    intent: Check an encoding job's progress
    question: How far along is a particular encoding job?
  - id: cancelJob
    intent: Cancel an encoding job
    question: How do I cancel a job that hasn't finished yet?
  phrasing_ops: 6
  slug: zencoder-jobs-api
- baseURL: https://app.zencoder.com/api/v2
  baseurl_source: declared
  description: Operations for getting output details and progress.
  name: Zencoder Outputs API
  phrasing_intents:
  - id: getOutputDetails
    intent: Get details of a job output
    question: What are the details of a specific output from my encoding job?
  - id: getOutputProgress
    intent: Get progress of an output file
    question: How far along is a particular output file in processing?
  phrasing_ops: 2
  slug: zencoder-outputs-api
- baseURL: https://app.zencoder.com/api/v2
  baseurl_source: declared
  description: Operations for getting reports.
  name: Zencoder Reports API
  phrasing_intents:
  - id: getUsageReport
    intent: Get video on-demand usage by day
    question: How many video on-demand minutes did I use each day?
  - id: getMinutesUsed
    intent: Get video minutes used (v2 endpoint)
    question: Does the v2 minutes-used report return the same data as the vod report?
  phrasing_ops: 2
  slug: zencoder-reports-api
artifact_total: 18
asyncapis:
- description: ''
  name: Zencoder Notifications Webhooks
  slug: zencoder-notifications-webhooks
collections:
- collection_type: open
  name: Zencoder Accounts API
  slug: open-zencoder-accounts-api
- collection_type: open
  name: Zencoder Accounts Inputs API
  slug: open-zencoder-inputs-api
- collection_type: open
  name: Zencoder Accounts Jobs API
  slug: open-zencoder-jobs-api
- collection_type: open
  name: Zencoder Accounts Outputs API
  slug: open-zencoder-outputs-api
- collection_type: open
  name: Zencoder Accounts Reports API
  slug: open-zencoder-reports-api
common:
- group: other
  title: Brightcove
  type: ParentCompany
  url: https://apis.io/providers/brightcove/
- group: other
  href: https://artifacts.apis.io/zencoder/capabilities/zencoder-capability-edges.yml
  title: Zencoder Business Capability Map
  type: CapabilityMap
  url: capabilities/zencoder-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/zencoder/security/zencoder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zencoder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zencoder.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zencoder.support.brightcove.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zencoder.support.brightcove.com/
- group: docs
  title: ''
  type: APIReference
  url: https://zencoder.support.brightcove.com/references/reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://zencoder.support.brightcove.com/getting-started/quick-start-zencoder.html
- group: operate
  title: ''
  type: Support
  url: https://zencoder.support.brightcove.com/support/index.html
- group: start
  title: ''
  type: SignUp
  url: https://app.zencoder.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.zencoder.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightcove.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightcove.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zencoder
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brightcove.com/
- group: operate
  href: https://artifacts.apis.io/zencoder/changelog/zencoder-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zencoder-changelog.yml
- group: build
  href: https://artifacts.apis.io/zencoder/packages/zencoder-packages.yml
  title: ''
  type: Packages
  url: packages/zencoder-packages.yml
- group: build
  href: https://artifacts.apis.io/zencoder/packages/zencoder-packages.yml
  title: ''
  type: SDKs
  url: packages/zencoder-packages.yml
- group: auth
  href: https://artifacts.apis.io/zencoder/authentication/zencoder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zencoder-authentication.yml
- group: design
  href: https://artifacts.apis.io/zencoder/conventions/zencoder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zencoder-conventions.yml
- group: design
  href: https://artifacts.apis.io/zencoder/errors/zencoder-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zencoder-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zencoder/lifecycle/zencoder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zencoder-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zencoder/data-model/zencoder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zencoder-data-model.yml
- group: design
  href: https://artifacts.apis.io/zencoder/conformance/zencoder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zencoder-conformance.yml
- group: design
  href: https://artifacts.apis.io/zencoder/asyncapi/zencoder-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zencoder-notifications-webhooks.yml
- group: start
  href: https://artifacts.apis.io/zencoder/sandbox/zencoder-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zencoder-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/zencoder/mcp/zencoder-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zencoder-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zencoder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/zencoder/overlays/zencoder-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zencoder-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zencoder/agentic-access/zencoder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zencoder-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/zencoder/llms/zencoder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zencoder-llms.txt
created: '2026-07-17'
description: Zencoder is a cloud-based video and audio encoding (transcoding) platform, now part of Brightcove, that turns source media into web-, mobile-, and broadcast-ready outputs at scale. Its REST API lets developers submit encoding jobs, generate multiple simultaneous outputs (MP4, HLS, DASH, HEVC/H.265, VP9, 4K/UHD, HDR10), apply captions, watermarks, clips, and thumbnails, protect content with DRM and encryption, and receive completion notifications via webhooks. Zencoder is known for its Emmy Award-winning Context Aware Encoding (CAE), no queue time, and per-minute usage-based pricing. The v2 API is organized around Jobs, Inputs, Outputs, Accounts, and Reports resources and authenticates with a Zencoder-Api-Key header (also accepted as an api_key query parameter). Originally an a16z / GV / 500 Global-backed startup, Zencoder was acquired by Brightcove and its API is documented and supported under the Brightcove developer surface.
image: https://zencoder.support.brightcove.com/assets/s-site-assets-favicons/apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: Zencoder
nav: Providers
network: true
overview: 'Zencoder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Inputs API, Jobs API, and 2 more. Tagged areas include Company, Video, Video Encoding, Transcoding, and Media.


  The Zencoder catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zencoder''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, changelog, authentication, and 24 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Zencoder API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 5
  slug: zencoder-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.55
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zencoder/zencoder-2026-08-17T083039.png
security:
- kind: authentication
  name: Zencoder Authentication
  slug: zencoder-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zencoder Domain Security
  slug: zencoder-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Cancel or resubmit an encoding job
  slug: zencoder-cancel-and-resubmit
  url: https://artifacts.apis.io/zencoder/skills/zencoder-cancel-and-resubmit.md
- name: Encode a video and monitor it to completion
  slug: zencoder-encode-and-monitor
  url: https://artifacts.apis.io/zencoder/skills/zencoder-encode-and-monitor.md
- name: Pull Zencoder usage and minutes reports
  slug: zencoder-usage-reporting
  url: https://artifacts.apis.io/zencoder/skills/zencoder-usage-reporting.md
slug: zencoder
tags:
- Company
- Video
- Video Encoding
- Transcoding
- Media
- Streaming
- Video Processing
- Cloud
- Brightcove
- Captions
- DRM
- HLS
website: https://zencoder.com
---
