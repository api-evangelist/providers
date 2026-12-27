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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.uxcam.com/v2
  baseurl_source: declared
  description: Custom and automatic events logged during sessions
  name: UXCam Events API
  slug: uxcam-events-api
- baseURL: https://api.uxcam.com/v2
  baseurl_source: declared
  description: Recorded usage sessions (qualitative list + quantitative analytics)
  name: UXCam Sessions API
  slug: uxcam-sessions-api
- baseURL: https://api.uxcam.com/v2
  baseurl_source: declared
  description: App users tracked by the UXCam SDK
  name: UXCam Users API
  slug: uxcam-users-api
artifact_total: 14
collections:
- collection_type: open
  name: UXCam Data Access Events API
  slug: open-uxcam-events-api
- collection_type: open
  name: UXCam Data Access Events Sessions API
  slug: open-uxcam-sessions-api
- collection_type: open
  name: UXCam Data Access Events Users API
  slug: open-uxcam-users-api
common:
- group: other
  href: https://artifacts.apis.io/uxcam/overlays/uxcam-data-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uxcam-data-access-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://uxcam.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.uxcam.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uxcam.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.uxcam.com/docs/data-access-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.uxcam.com/docs/what-is-uxcam
- group: operate
  title: ''
  type: Support
  url: https://help.uxcam.com
- group: company
  title: ''
  type: Blog
  url: https://uxcam.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uxcam
- group: commercial
  title: ''
  type: Pricing
  url: https://uxcam.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.uxcam.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.uxcam.com/en/articles/10222767-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uxcam.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uxcam.com
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/9127779/2s935it5r2
- group: build
  href: https://artifacts.apis.io/uxcam/postman/uxcam-data-access-v2-postman.json
  title: ''
  type: PostmanCollection
  url: postman/uxcam-data-access-v2-postman.json
- group: operate
  href: https://artifacts.apis.io/uxcam/changelog/uxcam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uxcam-changelog.yml
- group: agent
  href: https://artifacts.apis.io/uxcam/mcp/uxcam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uxcam-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uxcam/llms/uxcam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uxcam-llms.txt
- group: build
  href: https://artifacts.apis.io/uxcam/packages/uxcam-packages.yml
  title: ''
  type: Packages
  url: packages/uxcam-packages.yml
- group: build
  href: https://artifacts.apis.io/uxcam/packages/uxcam-packages.yml
  title: ''
  type: SDKs
  url: packages/uxcam-packages.yml
- group: agent
  href: https://artifacts.apis.io/uxcam/well-known/uxcam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uxcam-well-known.yml
- group: auth
  href: https://artifacts.apis.io/uxcam/well-known/uxcam-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uxcam-security.txt
- group: auth
  href: https://artifacts.apis.io/uxcam/authentication/uxcam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uxcam-authentication.yml
- group: design
  href: https://artifacts.apis.io/uxcam/conventions/uxcam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uxcam-conventions.yml
- group: design
  href: https://artifacts.apis.io/uxcam/errors/uxcam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uxcam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uxcam/lifecycle/uxcam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uxcam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uxcam/conformance/uxcam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uxcam-conformance.yml
- group: design
  href: https://artifacts.apis.io/uxcam/data-model/uxcam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uxcam-data-model.yml
- group: auth
  href: https://artifacts.apis.io/uxcam/security/uxcam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uxcam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uxcam/security/uxcam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uxcam-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://uxcam.com/bug-bounty
- group: agent
  href: https://artifacts.apis.io/uxcam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/uxcam/terms/uxcam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uxcam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/uxcam/privacy/uxcam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uxcam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/uxcam/eligibility/uxcam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/uxcam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/uxcam/ai-preferences/uxcam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/uxcam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/uxcam/data-license/uxcam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uxcam-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://uxcam.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: UXCam is a mobile-first product analytics and session replay platform that helps product, UX, and engineering teams understand how people actually use their apps. SDKs for Android, iOS, React Native, Flutter, Cordova, Xamarin/MAUI, NativeScript, and the web capture session recordings, heatmaps, gestures, crashes, and custom events with built-in PII occlusion, while the Data Access API exposes session, user, and event analytics programmatically and an official MCP server guides agent-driven SDK integration.
image: https://github.com/uxcam.png
layout: provider
mcp_servers:
- description: Remote MCP server at integration.mcp.uxcam.com over streamable HTTP; 3 tools listed.
  name: UXCam MCP Server
  slug: uxcam-integration
modified: '2026-07-21'
name: UXCam
nav: Providers
network: true
overview: 'UXCam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Events API, Sessions API, and Users API. Tagged areas include Company, Product Analytics, Session Replay, Mobile Analytics, and Heatmaps.


  The UXCam catalog on APIs.io includes 1 Spectral governance ruleset.


  UXCam''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: UXCam API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: uxcam-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 43.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.88
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 16.1
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 45.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/uxcam/uxcam-2026-08-17T082703.png
security:
- kind: authentication
  name: UXCam Authentication
  slug: uxcam-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: UXCam Domain Security
  slug: uxcam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UXCam Vulnerability Disclosure
  slug: uxcam-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Analyze user cohorts in UXCam
  slug: uxcam-analyze-user-cohorts
  url: https://artifacts.apis.io/uxcam/skills/uxcam-analyze-user-cohorts.md
- name: Export event analytics from UXCam
  slug: uxcam-export-event-analytics
  url: https://artifacts.apis.io/uxcam/skills/uxcam-export-event-analytics.md
- name: Triage problem sessions in UXCam
  slug: uxcam-triage-problem-sessions
  url: https://artifacts.apis.io/uxcam/skills/uxcam-triage-problem-sessions.md
slug: uxcam
tags:
- Company
- Product Analytics
- Session Replay
- Mobile Analytics
- Heatmaps
- User Experience
- Crash Reporting
website: https://uxcam.com
---
