---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: paginated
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
  score: 24.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The Analysis API from Emerge Tools — 1 operation(s) for analysis.
  name: Emerge Tools Analysis API
  phrasing_intents:
  - id: getAnalysis
    intent: Get PR app size analysis
    question: How do I see the app size analysis for a PR?
  phrasing_ops: 1
  slug: emerge-tools-analysis-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The AppHistory API from Emerge Tools — 1 operation(s) for apphistory.
  name: Emerge Tools AppHistory API
  phrasing_intents:
  - id: getAppHistory
    intent: List recent app builds
    question: What builds have been uploaded for my app recently?
  phrasing_ops: 1
  slug: emerge-tools-apphistory-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The BuildDetails API from Emerge Tools — 1 operation(s) for builddetails.
  name: Emerge Tools BuildDetails API
  phrasing_intents:
  - id: getBuildDetails
    intent: Get build details for an app
    question: How do I see the size breakdown of an iOS build by module?
  phrasing_ops: 1
  slug: emerge-tools-builddetails-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The Comment API from Emerge Tools — 1 operation(s) for comment.
  name: Emerge Tools Comment API
  phrasing_intents:
  - id: getComment
    intent: Get a PR comment comparing two builds
    question: What changed between two builds in my pull request?
  phrasing_ops: 1
  slug: emerge-tools-comment-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The DeadCode API from Emerge Tools — 1 operation(s) for deadcode.
  name: Emerge Tools DeadCode API
  phrasing_intents:
  - id: postDeadCodeExport
    intent: Export Reaper dead code analysis results
    question: How do I get the Reaper dead code analysis for a build?
  phrasing_ops: 1
  slug: emerge-tools-deadcode-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The GetPerfTest API from Emerge Tools — 1 operation(s) for getperftest.
  name: Emerge Tools GetPerfTest API
  phrasing_intents:
  - id: getGetPerfTest
    intent: Get performance test results
    question: How do I see the results of a performance test?
  phrasing_ops: 1
  slug: emerge-tools-getperftest-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The Snapshots API from Emerge Tools — 3 operation(s) for snapshots.
  name: Emerge Tools Snapshots API
  phrasing_intents:
  - id: post_v1_snapshots_skip
    intent: Skip the snapshot check on a PR
    question: How do I let a PR merge without a snapshot comparison?
  - id: get_v2_snapshots_diff
    intent: Compare snapshot sizes between builds
    question: How much did the app size change between two builds?
  - id: put_v2_snapshots_ignore
    intent: Ignore a snapshot difference
    question: How do I stop an ignored snapshot difference from triggering alerts?
  phrasing_ops: 3
  slug: emerge-tools-snapshots-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The Trace API from Emerge Tools — 1 operation(s) for trace.
  name: Emerge Tools Trace API
  phrasing_intents:
  - id: postTrace
    intent: Get a trace download URL for a test span
    question: How do I download the trace file for a performance test span?
  phrasing_ops: 1
  slug: emerge-tools-trace-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The Upload API from Emerge Tools — 1 operation(s) for upload.
  name: Emerge Tools Upload API
  phrasing_intents:
  - id: postUpload
    intent: Request a signed URL to upload build size data
    question: How do I get a signed URL to upload a build's size data?
  phrasing_ops: 1
  slug: emerge-tools-upload-api
- baseURL: https://api.emergetools.com/
  baseurl_source: declared
  description: The UploadFromLink API from Emerge Tools — 1 operation(s) for uploadfromlink.
  name: Emerge Tools UploadFromLink API
  phrasing_intents:
  - id: postUploadFromLink
    intent: Upload a build from a download link
    question: How do I upload an app build when I only have a download link?
  phrasing_ops: 1
  slug: emerge-tools-uploadfromlink-api
artifact_total: 29
collections:
- collection_type: open
  name: Emerge Analysis API
  slug: open-emerge-tools-analysis-api
- collection_type: open
  name: Emerge Analysis AppHistory API
  slug: open-emerge-tools-apphistory-api
- collection_type: open
  name: Emerge Analysis BuildDetails API
  slug: open-emerge-tools-builddetails-api
- collection_type: open
  name: Emerge Analysis Comment API
  slug: open-emerge-tools-comment-api
- collection_type: open
  name: Emerge Analysis DeadCode API
  slug: open-emerge-tools-deadcode-api
- collection_type: open
  name: Emerge Analysis GetPerfTest API
  slug: open-emerge-tools-getperftest-api
- collection_type: open
  name: Emerge Analysis Snapshots API
  slug: open-emerge-tools-snapshots-api
- collection_type: open
  name: Emerge Analysis Trace API
  slug: open-emerge-tools-trace-api
- collection_type: open
  name: Emerge Analysis Upload API
  slug: open-emerge-tools-upload-api
- collection_type: open
  name: Emerge Analysis UploadFromLink API
  slug: open-emerge-tools-uploadfromlink-api
common:
- group: commercial
  href: https://artifacts.apis.io/emerge-tools/plans/emerge-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emerge-tools-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.emergetools.com/rss.xml
- group: other
  href: https://artifacts.apis.io/emerge-tools/capabilities/emerge-tools-capability-edges.yml
  title: Emerge Tools Business Capability Map
  type: CapabilityMap
  url: capabilities/emerge-tools-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/emerge-tools/overlays/emerge-tools-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/emerge-tools-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/emerge-tools/terms/emerge-tools-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emerge-tools-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emerge-tools/privacy/emerge-tools-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emerge-tools-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emerge-tools/compliance/emerge-tools-compliance.yml
  title: ''
  type: Attestations
  url: compliance/emerge-tools-compliance.yml
- group: other
  href: https://artifacts.apis.io/emerge-tools/eligibility/emerge-tools-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emerge-tools-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/emerge-tools/ai-preferences/emerge-tools-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/emerge-tools-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/emerge-tools/data-license/emerge-tools-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emerge-tools-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://emergetools.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.emergetools.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.emergetools.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.emergetools.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.emergetools.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.emergetools.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EmergeTools
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emergetools.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.emergetools.com/api/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emergetools.com/Emerge-Tools-Terms-of-Service-03_10_2024.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emergetools.com/Emerge-Tools-Privacy-Policy-03_10_2024.pdf
- group: auth
  href: https://artifacts.apis.io/emerge-tools/authentication/emerge-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emerge-tools-authentication.yml
- group: auth
  href: https://artifacts.apis.io/emerge-tools/security/emerge-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emerge-tools-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/emerge-tools/security/emerge-tools-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emerge-tools-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.emergetools.com/security
- group: auth
  href: https://artifacts.apis.io/emerge-tools/security/emerge-tools-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/emerge-tools-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.emergetools.com/security
- group: design
  href: https://artifacts.apis.io/emerge-tools/conformance/emerge-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emerge-tools-conformance.yml
- group: build
  href: https://artifacts.apis.io/emerge-tools/packages/emerge-tools-packages.yml
  title: ''
  type: Packages
  url: packages/emerge-tools-packages.yml
- group: build
  href: https://artifacts.apis.io/emerge-tools/packages/emerge-tools-packages.yml
  title: ''
  type: SDKs
  url: packages/emerge-tools-packages.yml
- group: build
  href: https://artifacts.apis.io/emerge-tools/cli/emerge-tools-cli.yml
  title: ''
  type: CLI
  url: cli/emerge-tools-cli.yml
- group: design
  href: https://artifacts.apis.io/emerge-tools/conventions/emerge-tools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emerge-tools-conventions.yml
- group: design
  href: https://artifacts.apis.io/emerge-tools/lifecycle/emerge-tools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emerge-tools-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/emerge-tools/lifecycle/emerge-tools-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/emerge-tools-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/emerge-tools/llms/emerge-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emerge-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/emerge-tools/well-known/emerge-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emerge-tools-well-known.yml
- group: agent
  href: https://artifacts.apis.io/emerge-tools/mcp/emerge-tools-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/emerge-tools-mcp.yml
- group: agent
  href: https://artifacts.apis.io/emerge-tools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Emerge Tools is a mobile developer-tools platform used by teams at DoorDash, Square, and Duolingo to ship faster, smaller, better-performing iOS and Android apps. Its products include Size Analysis (monitor and reduce app size with PR alerts and competitor benchmarking), Snapshots (visual regression testing for SwiftUI and Jetpack Compose), Build Distribution (share iOS/Android builds via QR or web), Reaper (runtime dead-code detection), Launch Booster (order-file startup optimization), and Performance testing. The Emerge API (OpenAPI 3.1.0, api.emergetools.com) exposes build upload, size/PR analysis, snapshot comparison, performance results, and Reaper dead-code export, authenticated with an X-API-Token key. Emerge is joining Sentry.
finops:
- has_sources: true
  method: derived
  name: Emerge Tools Finops
  primary_unit: ''
  service_category: ''
  slug: emerge-tools-finops
  template: true
image: https://emergeassets.s3.us-west-1.amazonaws.com/seo/default-seo.png
layout: provider
modified: '2026-10-06'
name: Emerge Tools
nav: Providers
network: true
overview: 'Emerge Tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analysis API, AppHistory API, BuildDetails API, and 7 more. Tagged areas include Company, B2B, Mobile, Developer Tools, and App Performance.


  The Emerge Tools catalog on APIs.io includes 1 Spectral governance ruleset.


  Emerge Tools'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 31 more developer resources.'
plans:
- name: Emerge Tools Plans Pricing
  plan_count: 3
  slug: emerge-tools-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Emerge Tools API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 3
  slug: emerge-tools-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.51
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 79.8
    contract_governance: 31.8
    contract_quality: 58.4
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 60.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/emerge-tools/emerge-tools-2026-07-25T213232.png
security:
- kind: authentication
  name: Emerge Tools Authentication
  slug: emerge-tools-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Emerge Tools Domain Security
  slug: emerge-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Emerge Tools Vulnerability Disclosure
  slug: emerge-tools-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Emerge Tools Trust Center
  slug: emerge-tools-trust-center
  summary_line: SOC 2 Type 1
skill_count: 2
skills:
- name: Review snapshot differences in a PR
  slug: emerge-tools-review-snapshot-diffs
  url: https://artifacts.apis.io/emerge-tools/skills/emerge-tools-review-snapshot-diffs.md
- name: Upload a build and read its size analysis
  slug: emerge-tools-upload-and-analyze-build
  url: https://artifacts.apis.io/emerge-tools/skills/emerge-tools-upload-and-analyze-build.md
slug: emerge-tools
tags:
- Company
- B2B
- Mobile
- Developer Tools
- App Performance
- Testing
- iOS
- Android
- DevOps
website: https://emergetools.com
---
