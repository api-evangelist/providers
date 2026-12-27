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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.use2.usertesting.com
  baseurl_source: declared
  description: The Clip API from UserTesting — 1 operation(s) for clip.
  name: UserTesting Clip API
  phrasing_intents:
  - id: getV1ClipByClipUuid
    intent: Get a video clip's embeddable player
    question: How do I get the embeddable video player link for a clip?
  phrasing_ops: 1
  slug: usertesting-clip-api
- baseURL: https://api.use2.usertesting.com
  baseurl_source: declared
  description: Retrieve session summaries and detailed session results from a test.
  name: UserTesting General Session Data API
  phrasing_intents:
  - id: SessionResultsController_getSessionSummaryResults
    intent: List session summaries for a test
    question: Which sessions completed in a test, newest first?
  - id: SessionResultsV3Controller_getSessionResults
    intent: Get a session's details
    question: What did a participant say in each task of a session?
  phrasing_ops: 2
  slug: usertesting-general-session-data-api
- baseURL: https://api.use2.usertesting.com
  baseurl_source: declared
  description: The Highlightreel API from UserTesting — 1 operation(s) for highlightreel.
  name: UserTesting Highlightreel API
  phrasing_intents:
  - id: getV1HighlightreelByHighlightReelToken
    intent: Get a highlight reel with its clips
    question: Can I embed a highlight reel in my app with its clips?
  phrasing_ops: 1
  slug: usertesting-highlightreel-api
- baseURL: https://api.use2.usertesting.com
  baseurl_source: declared
  description: Access Quality of Experience Scores (QXscores) calculated from a test's completed sessions.
  name: UserTesting QXscore Data API
  phrasing_intents:
  - id: TestResultsController_getQxScoreResponse
    intent: Get the Quality of Experience score for an interaction test
    question: What is the Quality of Experience score for an interaction test?
  phrasing_ops: 1
  slug: usertesting-qxscore-data-api
- baseURL: https://api.use2.usertesting.com
  baseurl_source: declared
  description: The Session API from UserTesting — 1 operation(s) for session.
  name: UserTesting Session API
  phrasing_intents:
  - id: getV1SessionBySessionUuid
    intent: Get a session's metadata
    question: What metadata is stored for one participant session?
  phrasing_ops: 1
  slug: usertesting-session-api
- baseURL: https://api.use2.usertesting.com
  baseurl_source: declared
  description: The Studies API from UserTesting — 2 operation(s) for studies.
  name: UserTesting Studies API
  phrasing_intents:
  - id: getV1StudiesByStudyUuidCompletedSessions
    intent: List completed sessions in a study
    question: What did each participant say in a completed study?
  - id: getV1StudiesByStudyUuid
    intent: Get a study's metadata and tasks
    question: What are the tasks and test plan settings of a study?
  phrasing_ops: 2
  slug: usertesting-studies-api
- baseURL: https://api.use2.usertesting.com
  baseurl_source: declared
  description: Access session video data, including transcripts, video download links, clips, and highlight reels.
  name: UserTesting Video Data API
  phrasing_intents:
  - id: SessionResultsController_getClipDetails
    intent: Get a link to download a session clip
    question: How do I download a clip from a session video?
  - id: SessionResultsController_getClips
    intent: List the clips in a session video
    question: Which clips were created from a session video?
  - id: SessionResultsController_getTranscriptVtt
    intent: Get the WebVTT transcript of a session
    question: Can I get a transcript of a live conversation or think-aloud session?
  - id: SessionResultsController_getVideoDownloadUrl
    intent: Get a link to download a session video
    question: How do I download the full video of a session?
  - id: TestResultsController_getHighlightReels
    intent: List the highlight reels of a test
    question: What highlight reels have been created for a test?
  - id: TestResultsController_getReelDetails
    intent: Get a link to download a highlight reel
    question: How do I download a highlight reel?
  phrasing_ops: 6
  slug: usertesting-video-data-api
- baseURL: https://api.use2.usertesting.com
  baseurl_source: declared
  description: The Workspaces API from UserTesting — 2 operation(s) for workspaces.
  name: UserTesting Workspaces API
  phrasing_intents:
  - id: getV1WorkspacesByWorkspaceUuid
    intent: List studies in a workspace
    question: What tests are in a particular workspace?
  - id: getV1Workspaces
    intent: List workspaces I can access
    question: Which workspaces can I access?
  phrasing_ops: 2
  slug: usertesting-workspaces-api
artifact_total: 29
collections:
- collection_type: open
  name: Integrations (v1) Clip API
  slug: open-usertesting-clip-api
- collection_type: open
  name: Integrations (v1) Clip General Session Data API
  slug: open-usertesting-general-session-data-api
- collection_type: open
  name: Integrations (v1) Clip Highlightreel API
  slug: open-usertesting-highlightreel-api
- collection_type: open
  name: Integrations (v1) Clip QXscore Data API
  slug: open-usertesting-qxscore-data-api
- collection_type: open
  name: Integrations (v1) Clip Session API
  slug: open-usertesting-session-api
- collection_type: open
  name: Integrations (v1) Clip Studies API
  slug: open-usertesting-studies-api
- collection_type: open
  name: Integrations (v1) Clip Video Data API
  slug: open-usertesting-video-data-api
- collection_type: open
  name: Integrations (v1) Clip Workspaces API
  slug: open-usertesting-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/usertesting/plans/usertesting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usertesting-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.usertesting.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.usertesting.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.usertesting.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.usertesting.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.usertesting.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/usertesting/authentication/usertesting-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usertesting-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usertesting/scopes/usertesting-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usertesting-scopes.yml
- group: agent
  href: https://artifacts.apis.io/usertesting/llms/usertesting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usertesting-llms.txt
- group: agent
  href: https://artifacts.apis.io/usertesting/well-known/usertesting-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usertesting-well-known.yml
- group: agent
  href: https://artifacts.apis.io/usertesting/mcp/usertesting-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usertesting-mcp.yml
- group: other
  href: https://artifacts.apis.io/usertesting/overlays/usertesting-results-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usertesting-results-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/usertesting/overlays/usertesting-legacy-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usertesting-legacy-v1-overlay.yaml
- group: design
  href: https://artifacts.apis.io/usertesting/conformance/usertesting-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usertesting-conformance.yml
- group: design
  href: https://artifacts.apis.io/usertesting/errors/usertesting-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usertesting-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usertesting/lifecycle/usertesting-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usertesting-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.usertesting.com/
- group: operate
  href: https://artifacts.apis.io/usertesting/rate-limits/usertesting-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usertesting-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/usertesting/conventions/usertesting-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usertesting-conventions.yml
- group: operate
  href: https://artifacts.apis.io/usertesting/changelog/usertesting-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usertesting-changelog.yml
- group: design
  href: https://artifacts.apis.io/usertesting/data-model/usertesting-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usertesting-data-model.yml
- group: agent
  href: https://artifacts.apis.io/usertesting/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/usertesting/packages/usertesting-packages.yml
  title: ''
  type: Packages
  url: packages/usertesting-packages.yml
- group: auth
  href: https://artifacts.apis.io/usertesting/security/usertesting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usertesting-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/usertesting/security/usertesting-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usertesting-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/usertesting
- group: auth
  href: https://artifacts.apis.io/usertesting/security/usertesting-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/usertesting-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.usertesting.com/
- group: operate
  title: ''
  type: Support
  url: https://support.usertesting.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://community.usertesting.com/
- group: company
  title: ''
  type: Blog
  url: https://www.usertesting.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usertesting
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usertesting.com/plans
- group: start
  title: ''
  type: Login
  url: https://www.usertesting.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usertesting.com/privacy-center/terms-of-use-enterprise-client
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usertesting.com/privacy-center/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/usertesting/terms/usertesting-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usertesting-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usertesting/privacy/usertesting-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usertesting-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usertesting/compliance/usertesting-compliance.yml
  title: ''
  type: Attestations
  url: compliance/usertesting-compliance.yml
- group: other
  href: https://artifacts.apis.io/usertesting/eligibility/usertesting-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usertesting-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/usertesting/ai-preferences/usertesting-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/usertesting-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/usertesting/data-license/usertesting-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/usertesting-data-license.yml
created: '2026-07-17'
description: 'UserTesting is a human insight platform for experience research: teams recruit vetted participants, run usability tests, surveys, live conversations, and interaction tests, and analyze session videos, transcripts, and QXscore experience metrics. Its developer surface at developer.usertesting.com exposes the Results API (v2) for programmatic access to session data, videos, transcripts, clips, highlight reels, and QXscores, plus Legacy (v1) endpoints for embedding content from classic tests. Authentication is OAuth 2.0 client credentials issued against its Okta authorization server, and an official MCP server (early access) connects the platform to Claude, ChatGPT, Figma Make, and other AI clients.'
finops:
- has_sources: true
  method: derived
  name: UserTesting Finops
  primary_unit: ''
  service_category: ''
  slug: usertesting-finops
  template: true
image: https://dka575ofm4ao0.cloudfront.net/pages-favicon_logos/original/880/U-Glyph-with_R_RGB_Blue_2x.png
layout: provider
mcp_servers:
- description: UserTesting ships an official MCP server, currently in limited early access. Per the product page, it connects UserTesting to Claude, ChatGPT, Figma Make, and other MCP clients so teams can recruit pa
  name: UserTesting MCP Server
  slug: usertesting
modified: '2026-07-21'
name: UserTesting
nav: Providers
network: true
overview: 'UserTesting publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Clip API, General Session Data API, Highlightreel API, and 5 more. Tagged areas include Company, User Research, Usability Testing, Human Insight, and Customer Experience.


  The UserTesting catalog on APIs.io includes 1 Spectral governance ruleset.


  UserTesting''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 35 more developer resources.'
plans:
- name: UserTesting Plans Pricing
  plan_count: 3
  slug: usertesting-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: UserTesting Rate Limits
  slug: usertesting-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: UserTesting API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: usertesting-rules
scopes:
- name: UserTesting Scopes
  scope_count: 1
  slug: usertesting-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 57.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.47
  coverage:
    artifact_dirs: 38
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 47.6
  previous_composite: 61.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/usertesting/usertesting-2026-08-17T082654.png
security:
- kind: authentication
  name: UserTesting Authentication
  slug: usertesting-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: UserTesting Domain Security
  slug: usertesting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UserTesting Vulnerability Disclosure
  slug: usertesting-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: UserTesting Trust Center
  slug: usertesting-trust-center
  summary_line: SOC 2, ISO 27001:2022 (auditor CoalFire), ISO 27701, CSA STAR, HIPAA, GDPR, CCPA
skill_count: 3
skills:
- name: Download session videos, transcripts, and clips
  slug: usertesting-download-session-media
  url: https://artifacts.apis.io/usertesting/skills/usertesting-download-session-media.md
- name: Pull all session results for a test
  slug: usertesting-pull-test-session-results
  url: https://artifacts.apis.io/usertesting/skills/usertesting-pull-test-session-results.md
- name: Track QXscore and export highlight reels
  slug: usertesting-qxscore-and-highlight-reels
  url: https://artifacts.apis.io/usertesting/skills/usertesting-qxscore-and-highlight-reels.md
slug: usertesting
tags:
- Company
- User Research
- Usability Testing
- Human Insight
- Customer Experience
- Surveys
- Video
- Transcripts
- Experience Metrics
website: https://www.usertesting.com
---
