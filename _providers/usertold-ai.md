---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 116
  human_in_the_loop: 5
  name: UserTold.ai Agentic Access
  operation_count: 200
  slug: usertold-ai-agentic-access
  summary_line: 200 operations · 116 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Auth API from UserTold.ai, for auth.
  name: UserTold.ai Auth API
  slug: usertold-ai-auth-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Billing API from UserTold.ai, for billing.
  name: UserTold.ai Billing API
  slug: usertold-ai-billing-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Conductor API from UserTold.ai, for conductor.
  name: UserTold.ai Conductor API
  slug: usertold-ai-conductor-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Data exports API from UserTold.ai, for data exports.
  name: UserTold.ai Data exports API
  slug: usertold-ai-data-exports-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Documentation API from UserTold.ai, for documentation.
  name: UserTold.ai Documentation API
  slug: usertold-ai-documentation-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Findings API from UserTold.ai, for findings.
  name: UserTold.ai Findings API
  slug: usertold-ai-findings-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The GitHub App API from UserTold.ai, for github app.
  name: UserTold.ai GitHub App API
  slug: usertold-ai-github-app-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Health API from UserTold.ai, for health.
  name: UserTold.ai Health API
  slug: usertold-ai-health-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Intake API from UserTold.ai, for intake.
  name: UserTold.ai Intake API
  slug: usertold-ai-intake-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Linear API from UserTold.ai, for linear.
  name: UserTold.ai Linear API
  slug: usertold-ai-linear-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The OAuth API from UserTold.ai, for oauth.
  name: UserTold.ai OAuth API
  slug: usertold-ai-oauth-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Organizations API from UserTold.ai, for organizations.
  name: UserTold.ai Organizations API
  slug: usertold-ai-organizations-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Overview API from UserTold.ai, for overview.
  name: UserTold.ai Overview API
  slug: usertold-ai-overview-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Projects API from UserTold.ai, for projects.
  name: UserTold.ai Projects API
  slug: usertold-ai-projects-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Providers API from UserTold.ai, for providers.
  name: UserTold.ai Providers API
  slug: usertold-ai-providers-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Public leaderboard API from UserTold.ai, for public leaderboard.
  name: UserTold.ai Public leaderboard API
  slug: usertold-ai-public-leaderboard-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Public projects API from UserTold.ai, for public projects.
  name: UserTold.ai Public projects API
  slug: usertold-ai-public-projects-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Recording invitations API from UserTold.ai, for recording invitations.
  name: UserTold.ai Recording invitations API
  slug: usertold-ai-recording-invitations-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Recording participants API from UserTold.ai, for recording participants.
  name: UserTold.ai Recording participants API
  slug: usertold-ai-recording-participants-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Retention API from UserTold.ai, for retention.
  name: UserTold.ai Retention API
  slug: usertold-ai-retention-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The SDK API from UserTold.ai, for sdk.
  name: UserTold.ai SDK API
  slug: usertold-ai-sdk-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Settings API from UserTold.ai, for settings.
  name: UserTold.ai Settings API
  slug: usertold-ai-settings-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Setup API from UserTold.ai, for setup.
  name: UserTold.ai Setup API
  slug: usertold-ai-setup-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Shared interviews API from UserTold.ai, for shared interviews.
  name: UserTold.ai Shared interviews API
  slug: usertold-ai-shared-interviews-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Signals API from UserTold.ai, for signals.
  name: UserTold.ai Signals API
  slug: usertold-ai-signals-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The Studies API from UserTold.ai, for studies.
  name: UserTold.ai Studies API
  slug: usertold-ai-studies-api
- baseURL: https://usertold.ai/api
  baseurl_source: declared
  description: The User API from UserTold.ai, for user.
  name: UserTold.ai User API
  slug: usertold-ai-user-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/usertold-ai/capabilities/usertold-ai-capability-edges.yml
  title: UserTold.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/usertold-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usertold-ai/agentic-access/usertold-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usertold-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/usertold-ai/rate-limits/usertold-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usertold-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/usertold-ai/plans/usertold-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usertold-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usertold-ai/rules/usertold-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/usertold-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/usertold-ai/json-ld/usertold-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usertold-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/usertold-ai/vocabulary/usertold-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usertold-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/usertold-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/usertold-ai/data-model/usertold-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usertold-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/usertold-ai/cli/usertold-ai-cli.yml
  title: ''
  type: CLI
  url: cli/usertold-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/usertold-ai/changelog/usertold-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usertold-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/usertold-ai/authentication/usertold-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usertold-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/usertold-ai/errors/usertold-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usertold-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usertold-ai/conformance/usertold-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usertold-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usertold-ai/llms/usertold-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usertold-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/usertold-ai/a2a/usertold-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/usertold-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/usertold-ai/well-known/usertold-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usertold-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/usertold-ai/well-known/usertold-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usertold-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/usertold-ai/hosts/usertold-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usertold-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/usertold-ai/vendors/usertold-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usertold-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usertold.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://usertold.ai/support
- group: auth
  title: ''
  type: Security
  url: https://usertold.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usertold.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://usertold.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://usertold.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://usertold.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://usertold.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://usertold.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://usertold.ai/docs/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usertold
- group: auth
  href: https://artifacts.apis.io/usertold-ai/security/usertold-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usertold-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usertold-ai/security/usertold-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usertold-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usertold.ai/
created: '2026-11-27'
description: UserTold.ai provides a platform that captures real user interactions within your product, allowing you to see exactly where users encounter difficulties. By recording tasks, actions, and feedback, it helps teams identify friction points, improve user experience, and train coding agents with authentic usage data. The service integrates seamlessly, offering analytics, visualizations, and actionable insights to drive product enhancements and reduce support overhead.
image: https://usertold.ai/social-preview.png
json_schemas:
- name: ApiIntakeCreateResponse
  property_count: 2
  slug: usertold-ai-api-intake-create-response
- name: ApiIntakeDetailResponse
  property_count: 3
  slug: usertold-ai-api-intake-detail-response
- name: ApiPublicProjectResponse
  property_count: 6
  slug: usertold-ai-api-public-project-response
- name: ApiSignalResponse
  property_count: 1
  slug: usertold-ai-api-signal-response
- name: ApiStudyPlacementPreviewResponse
  property_count: 0
  slug: usertold-ai-api-study-placement-preview-response
- name: ApiStudyResponse
  property_count: 4
  slug: usertold-ai-api-study-response
jsonld:
- class_count: 24
  name: Usertold Ai Context
  property_count: 56
  slug: usertold-ai-context
layout: provider
modified: '2026-11-27'
name: UserTold.ai
nav: Providers
network: true
overview: 'UserTold.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Auth API, Billing API, Conductor API, and 24 more. Tagged areas include Artificial Intelligence, Analytics, User Experience, Feedback, and Platform.


  The UserTold.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UserTold.ai''s developer surface includes CLI, changelog, authentication, support, pricing, documentation, getting-started guide, and 27 more developer resources.'
plans:
- name: UserTold.ai Plans Pricing
  plan_count: 2
  slug: usertold-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: UserTold.ai Rate Limits
  slug: usertold-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: UserTold.ai API Rules
  rule_count: 45
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 7
  slug: usertold-ai-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.7
    developer_ergonomics: 59.8
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UserTold.ai Authentication
  slug: usertold-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: UserTold.ai Domain Security
  slug: usertold-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UserTold.ai Vulnerability Disclosure
  slug: usertold-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usertold-ai
tags:
- Artificial Intelligence
- Analytics
- User Experience
- Feedback
- Platform
website: https://usertold.ai/
---
