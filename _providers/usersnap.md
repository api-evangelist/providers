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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Usersnap Agentic Access
  operation_count: 8
  slug: usersnap-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- baseURL: https://platform.usersnap.com/v0.1
  baseurl_source: declared
  description: Feedback related endpoints
  name: Usersnap Feedback API
  phrasing_intents:
  - id: getProjectFeedbacks
    intent: List feedback for a project
    question: What feedback has been filed for a particular project?
  - id: getProjectFeedbacksCount
    intent: Count feedbacks for a project
    question: How many feedbacks has my product received?
  - id: filterProjectFeedbacks
    intent: Filter a project's feedbacks
    question: Can I filter feedbacks by status or type?
  - id: filterProjectFeedbacksCount
    intent: Count filtered feedbacks for a project
    question: How many feedbacks match my filter?
  phrasing_ops: 4
  slug: usersnap-feedback-api
- baseURL: https://platform.usersnap.com/v0.1
  baseurl_source: declared
  description: Available options for submission
  name: Usersnap Pre Submit API
  phrasing_intents:
  - id: getProjectMetrics
    intent: List a project's metrics
    question: Which metrics can I track for my Usersnap project?
  - id: getProjectAssignees
    intent: List a project's assignees
    question: Who are the assignees set up for my project?
  phrasing_ops: 2
  slug: usersnap-pre-submit-api
- baseURL: https://platform.usersnap.com/v0.1
  baseurl_source: declared
  description: Project related endpoints
  name: Usersnap Project API
  phrasing_intents:
  - id: getProjects
    intent: List projects I can access
    question: Which Usersnap projects can I work on?
  phrasing_ops: 1
  slug: usersnap-project-api
- baseURL: https://platform.usersnap.com/v0.1
  baseurl_source: declared
  description: Submit feedback
  name: Usersnap Submit API
  phrasing_intents:
  - id: submitFeedback
    intent: Submit feedback to a Usersnap project
    question: How do I send a user's feedback to a project?
  phrasing_ops: 1
  slug: usersnap-submit-api
artifact_total: 26
asyncapis:
- description: ''
  name: Usersnap Webhooks
  slug: usersnap-webhooks
collections:
- collection_type: postman
  name: Usersnap feedback API
  slug: postman-usersnap-feedback-api
- collection_type: postman
  name: Usersnap feedback pre_submit API
  slug: postman-usersnap-pre-submit-api
- collection_type: postman
  name: Usersnap feedback project API
  slug: postman-usersnap-project-api
- collection_type: postman
  name: Usersnap feedback submit API
  slug: postman-usersnap-submit-api
- collection_type: open
  name: Usersnap feedback API
  slug: open-usersnap-feedback-api
- collection_type: open
  name: Usersnap feedback pre_submit API
  slug: open-usersnap-pre-submit-api
- collection_type: open
  name: Usersnap feedback project API
  slug: open-usersnap-project-api
- collection_type: open
  name: Usersnap feedback submit API
  slug: open-usersnap-submit-api
common:
- group: commercial
  href: https://artifacts.apis.io/usersnap/plans/usersnap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usersnap-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://usersnap.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://usersnap.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/usersnap/capabilities/usersnap-capability-edges.yml
  title: Usersnap Business Capability Map
  type: CapabilityMap
  url: capabilities/usersnap-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/usersnap/overlays/usersnap-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/usersnap-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/usersnap/overview
- group: agent
  href: https://artifacts.apis.io/usersnap/agentic-access/usersnap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usersnap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/usersnap/security/usersnap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usersnap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usersnap/security/usersnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usersnap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usersnap.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.usersnap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.usersnap.com/docs/getting-started-with-usersnap
- group: docs
  title: ''
  type: APIReference
  url: https://help.usersnap.com/reference/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.usersnap.com/docs/getting-started-with-usersnap
- group: operate
  title: ''
  type: Support
  url: https://usersnap.com/contact
- group: company
  title: ''
  type: Blog
  url: https://usersnap.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://usersnap.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.usersnap.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usersnap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usersnap.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usersnap.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://usersnap.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.usersnap.com/
- group: auth
  title: ''
  type: Security
  url: https://usersnap.com/security
- group: auth
  href: https://artifacts.apis.io/usersnap/security/usersnap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/usersnap-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://usersnap.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://portal.usersnap.com/changelog/2bdcb520-7c12-4691-b9fe-94784b8bd8d6
- group: operate
  href: https://artifacts.apis.io/usersnap/changelog/usersnap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usersnap-changelog.yml
- group: agent
  href: https://artifacts.apis.io/usersnap/llms/usersnap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usersnap-llms.txt
- group: agent
  href: https://artifacts.apis.io/usersnap/mcp/usersnap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usersnap-mcp.yml
- group: build
  href: https://artifacts.apis.io/usersnap/packages/usersnap-packages.yml
  title: ''
  type: Packages
  url: packages/usersnap-packages.yml
- group: build
  href: https://artifacts.apis.io/usersnap/packages/usersnap-packages.yml
  title: ''
  type: SDKs
  url: packages/usersnap-packages.yml
- group: agent
  href: https://artifacts.apis.io/usersnap/well-known/usersnap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usersnap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/usersnap/authentication/usersnap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usersnap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usersnap/scopes/usersnap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/usersnap-scopes.yml
- group: design
  href: https://artifacts.apis.io/usersnap/errors/usersnap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usersnap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usersnap/conventions/usersnap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usersnap-conventions.yml
- group: design
  href: https://artifacts.apis.io/usersnap/conformance/usersnap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usersnap-conformance.yml
- group: design
  href: https://artifacts.apis.io/usersnap/lifecycle/usersnap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/usersnap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/usersnap/data-model/usersnap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usersnap-data-model.yml
- group: design
  href: https://artifacts.apis.io/usersnap/components/usersnap-components.yml
  title: ''
  type: Components
  url: components/usersnap-components.yml
- group: design
  href: https://artifacts.apis.io/usersnap/asyncapi/usersnap-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usersnap-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/usersnap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/usersnap/terms/usersnap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usersnap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usersnap/privacy/usersnap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usersnap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/usersnap/compliance/usersnap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/usersnap-compliance.yml
- group: other
  href: https://artifacts.apis.io/usersnap/eligibility/usersnap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/usersnap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/usersnap/data-license/usersnap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/usersnap-data-license.yml
created: '2026-07-17'
description: Usersnap is a user feedback platform from Perg/Linz, Austria that lets product, development, customer success, and marketing teams capture, organize, and act on user feedback with embeddable widgets for screenshots, screen recordings, ratings, and surveys. Beyond the widgets, Usersnap ships a plan-gated platform REST API (JWT bearer auth) for submitting and querying feedback, HMAC-signed webhooks, an official npm browser package, and a hosted MCP server (mcp.usersnap.com) secured with OAuth 2.1 + PKCE so AI assistants can query feedback and create opportunities.
finops:
- has_sources: true
  method: derived
  name: Usersnap Finops
  primary_unit: subscription
  service_category: ''
  slug: usersnap-finops
  template: false
image: https://github.com/usersnap.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.usersnap.com over HTTP.
  name: Usersnap MCP Server
  slug: usersnap
modified: '2026-10-06'
name: Usersnap
nav: Providers
network: true
overview: 'Usersnap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Feedback API, Pre Submit API, Project API, and 1 more. Tagged areas include Company, Feedback, Bug Tracking, Customer Experience, and Product Management.


  The Usersnap catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Usersnap''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Usersnap Plans Pricing
  plan_count: 5
  slug: usersnap-plans-pricing
- name: Usersnap Price Estimates
  plan_count: 0
  slug: usersnap-price-estimates
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Usersnap API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: usersnap-rules
scopes:
- name: Usersnap Scopes
  scope_count: 2
  slug: usersnap-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.91
  coverage:
    artifact_dirs: 42
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/usersnap/usersnap-2026-08-17T082655.png
security:
- kind: authentication
  name: Usersnap Authentication
  slug: usersnap-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Usersnap Domain Security
  slug: usersnap-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Usersnap Vulnerability Disclosure
  slug: usersnap-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Usersnap Trust Center
  slug: usersnap-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Pull and filter feedback from Usersnap
  slug: usersnap-pull-and-filter-feedback
  url: https://artifacts.apis.io/usersnap/skills/usersnap-pull-and-filter-feedback.md
- name: Submit user feedback to a Usersnap project
  slug: usersnap-submit-feedback
  url: https://artifacts.apis.io/usersnap/skills/usersnap-submit-feedback.md
slug: usersnap
tags:
- Company
- Feedback
- Bug Tracking
- Customer Experience
- Product Management
- Surveys
- Software-as-a-Service
website: https://usersnap.com
---
