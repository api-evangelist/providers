---
access_model:
  confidence: medium
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 126
  human_in_the_loop: 6
  name: Snapvisor Agentic Access
  operation_count: 179
  slug: snapvisor-io-agentic-access
  summary_line: 179 operations · 126 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Retrieve account-level build and screenshot metrics over time.
  name: Snapvisor Analytics API
  slug: snapvisor-io-analytics-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Exchange CI and CLI credentials for a Snapvisor project token. Use these endpoints to obtain the bearer token that authenticates every other request.
  name: Snapvisor Authentication API
  slug: snapvisor-io-authentication-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Run actions when a build event matches your conditions — post to Slack, Microsoft Teams or Discord when a build completes or is reviewed.
  name: Snapvisor Automations API
  slug: snapvisor-io-automations-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Read a team's plan and usage, list plans, and start an upgrade, a cancellation or a spend limit change. Payment pages open through single-use links.
  name: Snapvisor Billing API
  slug: snapvisor-io-billing-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Create, finalize, update, and inspect visual testing builds, including their screenshot diffs. This is the core of the visual testing workflow.
  name: Snapvisor Builds API
  slug: snapvisor-io-builds-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: 'Collaborate on builds with threaded comments: post and edit comments, react with emojis, resolve threads, and manage notification subscriptions.'
  name: Snapvisor Comments API
  slug: snapvisor-io-comments-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Create, finalize, and resolve deployments to publish and serve project artifacts.
  name: Snapvisor Deployments API
  slug: snapvisor-io-deployments-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: 'Free endpoints with no key: compare two images with the same diff engine every build uses. Limited per address; see each operation.'
  name: Snapvisor Free tools API
  slug: snapvisor-io-free-tools-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: 'List, connect, check and disconnect the services an account uses: GitHub, GitLab, Cursor Origin, Slack, Discord, Microsoft Teams, and your own sign-in identities.'
  name: Snapvisor Integrations API
  slug: snapvisor-io-integrations-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Upload standalone images and videos, with no build or test run behind them, and get back a shareable URL plus ready-to-paste Markdown. Built for embedding a screenshot or a screen recording in the pul
  name: Snapvisor Media API
  slug: snapvisor-io-media-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: 'Manage who is on a team and what they can reach: list members, change their role, remove them, and send or cancel invitations.'
  name: Snapvisor Members API
  slug: snapvisor-io-members-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Retrieve project metadata, either by slug or for the project tied to the current token.
  name: Snapvisor Projects API
  slug: snapvisor-io-projects-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: The Repos API from Snapvisor — 1 operation(s) for repos.
  name: Snapvisor Repos API
  slug: snapvisor-io-repos-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Submit, list, and dismiss reviews to approve or reject the changes captured in a build.
  name: Snapvisor Reviews API
  slug: snapvisor-io-reviews-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Send a request to the support team and list the requests you sent. Replies arrive by email.
  name: Snapvisor Support API
  slug: snapvisor-io-support-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: The Teams API from Snapvisor — 3 operation(s) for teams.
  name: Snapvisor Teams API
  slug: snapvisor-io-teams-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Inspect a test's flakiness — how often it changed and how erratically — list the changes that keep coming back, and ignore the ones that are only noise.
  name: Snapvisor Tests API
  slug: snapvisor-io-tests-api
- baseURL: https://api.snapvisor.io/v2
  baseurl_source: declared
  description: Retrieve information about the user authenticated by the current personal access token.
  name: Snapvisor Users API
  slug: snapvisor-io-users-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/snapvisor-io/capabilities/snapvisor-io-capability-edges.yml
  title: Snapvisor Business Capability Map
  type: CapabilityMap
  url: capabilities/snapvisor-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snapvisor-io/agentic-access/snapvisor-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snapvisor-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/snapvisor-io/plans/snapvisor-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snapvisor-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snapvisor-io/rules/snapvisor-io-rules.yml
  title: ''
  type: Spectral
  url: rules/snapvisor-io-rules.yml
- group: design
  href: https://artifacts.apis.io/snapvisor-io/json-ld/snapvisor-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snapvisor-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/snapvisor-io/vocabulary/snapvisor-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snapvisor-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/snapvisor-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/snapvisor-io/data-model/snapvisor-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snapvisor-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/snapvisor-io/cli/snapvisor-io-cli.yml
  title: ''
  type: CLI
  url: cli/snapvisor-io-cli.yml
- group: design
  href: https://artifacts.apis.io/snapvisor-io/conventions/snapvisor-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/snapvisor-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/snapvisor-io/conventions/snapvisor-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/snapvisor-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/snapvisor-io/security/snapvisor-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/snapvisor-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snapvisor-io/authentication/snapvisor-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snapvisor-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/snapvisor-io/errors/snapvisor-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snapvisor-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snapvisor-io/conformance/snapvisor-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snapvisor-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snapvisor-io/llms/snapvisor-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapvisor-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/snapvisor-io/well-known/snapvisor-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snapvisor-io-security.txt
- group: agent
  href: https://artifacts.apis.io/snapvisor-io/well-known/snapvisor-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snapvisor-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/snapvisor-io/hosts/snapvisor-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snapvisor-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/snapvisor-io/vendors/snapvisor-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snapvisor-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/snapvisor-io/packages/snapvisor-io-packages.yml
  title: ''
  type: SDKs
  url: packages/snapvisor-io-packages.yml
- group: build
  href: https://artifacts.apis.io/snapvisor-io/packages/snapvisor-io-packages.yml
  title: ''
  type: Packages
  url: packages/snapvisor-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snapvisor.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.snapvisor.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snapvisor.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.snapvisor.io/signup
- group: docs
  title: ''
  type: APIReference
  url: https://snapvisor.io/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/snapvisor-io/scopes/snapvisor-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/snapvisor-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/snapvisor-io/security/snapvisor-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snapvisor-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snapvisor-io/security/snapvisor-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapvisor-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snapvisor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://snapvisor.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://snapvisor.io/docs/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://snapvisor.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://snapvisor.io/docs/team-members-and-roles
created: '2026-11-24'
description: Snapvisor provides visual regression testing and review workflow for web applications. It captures screenshots of pages, detects visual changes, and lets teams approve or reject updates via pull‑request status checks. Snapvisor integrates with CI/CD tools like GitHub, GitLab, Playwright, Cypress, Storybook, and Puppeteer, offering self‑hosting options, role‑based access, SSO/SAML, and usage‑based pricing. The platform is built on an open‑source engine and includes an MCP server for AI agents to create builds and run visual diffs.
image: https://snapvisor.io/og.png
json_schemas:
- name: AccountAnalytics
  property_count: 2
  slug: snapvisor-io-account-analytics
- name: BillingStatus
  property_count: 7
  slug: snapvisor-io-billing-status
- name: Build
  property_count: 12
  slug: snapvisor-io-build
- name: Media
  property_count: 21
  slug: snapvisor-io-media
- name: ScreenshotInput
  property_count: 8
  slug: snapvisor-io-screenshot-input
- name: SnapshotDiff
  property_count: 11
  slug: snapvisor-io-snapshot-diff
jsonld:
- class_count: 87
  name: Snapvisor Io Context
  property_count: 215
  slug: snapvisor-io-context
layout: provider
modified: '2026-11-24'
name: Snapvisor
nav: Providers
network: true
overview: 'Snapvisor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Analytics API, Authentication API, Automations API, and 15 more. Tagged areas include Visual Regression, CI/CD, Open Source, Software-as-a-Service, and AI Integration.


  The Snapvisor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Snapvisor''s developer surface includes CLI, authentication, signup flow, API reference, documentation, pricing, getting-started guide, and 28 more developer resources.'
plans:
- name: Snapvisor Plans Pricing
  plan_count: 3
  slug: snapvisor-io-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Snapvisor API Rules
  rule_count: 71
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 17
  slug: snapvisor-io-rules
scopes:
- name: Snapvisor Scopes
  scope_count: 16
  slug: snapvisor-io-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.43
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 62.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Snapvisor Authentication
  slug: snapvisor-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Snapvisor Domain Security
  slug: snapvisor-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Snapvisor Vulnerability Disclosure
  slug: snapvisor-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: snapvisor-io-create-and-link-project
  slug: snapvisor-io-create-and-link-project
  url: https://artifacts.apis.io/snapvisor-io/skills/snapvisor-io-create-and-link-project.md
- name: snapvisor-io-manage-api-keys
  slug: snapvisor-io-manage-api-keys
  url: https://artifacts.apis.io/snapvisor-io/skills/snapvisor-io-manage-api-keys.md
- name: snapvisor-io-team-invite-flow
  slug: snapvisor-io-team-invite-flow
  url: https://artifacts.apis.io/snapvisor-io/skills/snapvisor-io-team-invite-flow.md
- name: snapvisor-io-upgrade-billing
  slug: snapvisor-io-upgrade-billing
  url: https://artifacts.apis.io/snapvisor-io/skills/snapvisor-io-upgrade-billing.md
slug: snapvisor-io
tags:
- Visual Regression
- CI/CD
- Open Source
- Software-as-a-Service
- AI Integration
website: https://snapvisor.io/
---
