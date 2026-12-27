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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Statable Stats API Agentic Access
  operation_count: 35
  slug: statable-stats-api-agentic-access
  summary_line: 35 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://statable.com/api/v1
  baseurl_source: declared
  description: Register an account and obtain its first API key without a browser. The only operations in this spec that take NO bearer token. Behind the server-side `API_BOOTSTRAP_ENABLED` flag; while it is off bot
  name: Statable Stats API Bootstrap API
  phrasing_intents:
  - id: bootstrapSendOTP
    intent: Email a one-time code to start onboarding
    question: How do I get a code to create a new account without credentials?
  - id: bootstrapVerifyOTP
    intent: Verify the code and get the first API key
    question: How do I turn the code from my email into my first API key?
  phrasing_ops: 2
  slug: statable-stats-api-bootstrap-api
- baseURL: https://statable.com/api/v1
  baseurl_source: declared
  description: Manage API keys (write surface). Requires the `keys:manage` scope and the server-side `API_WRITE_ENABLED` flag; while the flag is off every route here answers 404 `write_disabled`. See docs/api-v1-wri
  name: Statable Stats API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my account's active API keys
    question: Which API keys have I created and not revoked?
  - id: createApiKey
    intent: Create an API key
    question: How do I mint a new API key for a script?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I kill an API key I no longer trust?
  - id: rotateApiKey
    intent: Issue a fresh secret for an API key
    question: How do I rotate an API key's secret without changing its scopes?
  - id: listApiKeyEvents
    intent: View an API key's audit trail
    question: What has happened to a particular API key over time?
  phrasing_ops: 5
  slug: statable-stats-api-keys-api
- baseURL: https://statable.com/api/v1
  baseurl_source: declared
  description: Create, change and delete sites (write surface). Requires the `sites:write` scope and the server-side `API_WRITE_ENABLED` flag; the snippet route needs only `read`. See docs/api-v1-write-surface.md §5
  name: Statable Stats API Sites API
  phrasing_intents:
  - id: createSite
    intent: Create a site and get its install snippet
    question: How do I create a new site and get the tracking snippet in one step?
  - id: updateSite
    intent: Change a site's URL, timezone or week start
    question: Can I change the URL a site tracks?
  - id: deleteSite
    intent: Delete a site and its tracking data
    question: How do I delete a site and all its goals, hostnames and blocklists?
  - id: getSiteSnippet
    intent: Get the install tag for a site
    question: Where do I get the script tag to install tracking on my site?
  - id: listSiteGoals
    intent: List a site's goals
    question: What goals are defined on my site?
  - id: createGoal
    intent: Create a goal on a site
    question: How do I create a goal that fires when a user scrolls a certain depth?
  - id: updateGoal
    intent: Replace a goal on a site
    question: How do I rename an existing goal on a site?
  - id: deleteGoal
    intent: Delete a goal from a site
    question: How do I delete a goal I no longer track?
  phrasing_ops: 21
  slug: statable-stats-api-sites-api
- baseURL: https://statable.com/api/v1
  baseurl_source: declared
  description: Read analytics data.
  name: Statable Stats API Stats API
  phrasing_intents:
  - id: listSites
    intent: List the sites my key can read
    question: Which Statable sites can my API key access?
  - id: query
    intent: Run an analytics query for a site
    question: How do I get page views and visits for a site over a date range?
  - id: getSubscription
    intent: Check my account's subscription state
    question: Is my account on a trial, and how many days left?
  - id: currentVisitors
    intent: Count live visitors on a site
    question: How many visitors are active on my site right now?
  - id: listPropKeys
    intent: List a site's custom property keys
    question: Which custom property keys has a site recorded?
  - id: listFunnels
    intent: List a site's conversion funnels
    question: What conversion funnels are configured on my site?
  - id: runFunnelReport
    intent: Run a saved funnel report
    question: How did visitors convert through a saved funnel over a date range?
  phrasing_ops: 7
  slug: statable-stats-api-stats-api
artifact_total: 20
common:
- group: company
  title: ''
  type: Blog
  url: https://statable.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://statable.com/blog/feed.xml
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.statable.com/mcp
- group: company
  title: ''
  type: Website
  url: https://statable.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://statable.com/docs/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://statable.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://statable.com/docs/getting-started/quick-start/
- group: operate
  title: ''
  type: Support
  url: https://statable.com/docs/help/service-status/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/key-arg
- group: commercial
  title: ''
  type: Pricing
  url: https://statable.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://statable.com/auth/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statable.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statable.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://statable.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://statable.com/gdpr
- group: operate
  title: ''
  type: StatusPage
  url: https://status.statable.com
- group: agent
  href: https://artifacts.apis.io/statable-stats-api/agentic-access/statable-stats-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/statable-stats-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/statable-stats-api/authentication/statable-stats-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statable-stats-api-authentication.yml
- group: auth
  href: https://artifacts.apis.io/statable-stats-api/scopes/statable-stats-api-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/statable-stats-api-scopes.yml
- group: auth
  href: https://artifacts.apis.io/statable-stats-api/security/statable-stats-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statable-stats-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/statable-stats-api/security/statable-stats-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/statable-stats-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/statable-stats-api/security/statable-stats-api-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/statable-stats-api-trust-center.yml
- group: design
  href: https://artifacts.apis.io/statable-stats-api/conformance/statable-stats-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statable-stats-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/statable-stats-api/well-known/statable-stats-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statable-stats-api-well-known.yml
- group: design
  href: https://artifacts.apis.io/statable-stats-api/errors/statable-stats-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/statable-stats-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/statable-stats-api/lifecycle/statable-stats-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/statable-stats-api-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/statable-stats-api/rate-limits/statable-stats-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/statable-stats-api-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/statable-stats-api/conventions/statable-stats-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/statable-stats-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/statable-stats-api/conventions/statable-stats-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/statable-stats-api-conventions.yml
- group: build
  href: https://artifacts.apis.io/statable-stats-api/packages/statable-stats-api-packages.yml
  title: ''
  type: Packages
  url: packages/statable-stats-api-packages.yml
- group: build
  href: https://artifacts.apis.io/statable-stats-api/packages/statable-stats-api-packages.yml
  title: ''
  type: SDKs
  url: packages/statable-stats-api-packages.yml
- group: build
  href: https://artifacts.apis.io/statable-stats-api/cli/statable-stats-api-cli.yml
  title: ''
  type: CLI
  url: cli/statable-stats-api-cli.yml
- group: design
  href: https://artifacts.apis.io/statable-stats-api/components/statable-stats-api-components.yml
  title: ''
  type: Components
  url: components/statable-stats-api-components.yml
- group: design
  href: https://artifacts.apis.io/statable-stats-api/data-model/statable-stats-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statable-stats-api-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/statable-stats-api/plans/statable-stats-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statable-stats-api-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/statable-stats-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/statable-stats-api/overlays/statable-stats-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/statable-stats-api-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/statable-stats-api/terms/statable-stats-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/statable-stats-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/statable-stats-api/privacy/statable-stats-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/statable-stats-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/statable-stats-api/compliance/statable-stats-api-compliance.yml
  title: ''
  type: Attestations
  url: compliance/statable-stats-api-compliance.yml
- group: other
  href: https://artifacts.apis.io/statable-stats-api/eligibility/statable-stats-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/statable-stats-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/statable-stats-api/ai-preferences/statable-stats-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/statable-stats-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/statable-stats-api/data-license/statable-stats-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/statable-stats-api-data-license.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://statable.com/changelog
created: '2026-09-18'
description: Privacy-first, cookieless web analytics from Statable (Key Arg B.V.), EU-hosted in the Netherlands with GDPR compliance and a ~2 KB tracking script. Exposes a server-side REST HTTP API with a public OpenAPI 3.1 contract, a hosted MCP server, an llms.txt, and a CLI for querying visitors, pages, sources, goals, funnels, custom events and live visitors.
finops:
- has_sources: true
  method: derived
  name: Statable Stats API Finops
  primary_unit: pageviews
  service_category: ''
  slug: statable-stats-api-finops
  template: false
image: https://statable.com/thumbnail.png
layout: provider
mcp_servers:
- description: ''
  name: Statable Stats API MCP Server
  slug: mcp
modified: '2026-10-06'
name: Statable Stats API
nav: Providers
network: true
overview: 'Statable Stats API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bootstrap API, Keys API, Sites API, and 1 more. Tagged areas include Analytics, Web Analytics, Cookieless, Privacy, and GDPR.


  The Statable Stats API catalog on APIs.io includes 1 Spectral governance ruleset.


  Statable Stats API''s developer surface includes engineering blog, documentation, getting-started guide, support, pricing, signup flow, authentication, and 37 more developer resources.'
plans:
- name: Statable Stats API Plans Pricing
  plan_count: 18
  slug: statable-stats-api-plans-pricing
- name: Statable Stats API Price Estimates
  plan_count: 0
  slug: statable-stats-api-price-estimates
random_paper: 11
rate_limits:
- limit_count: 0
  name: Statable Stats API Rate Limits
  slug: statable-stats-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Statable Stats API API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 7
  slug: statable-stats-api-rules
scopes:
- name: Statable Stats API Scopes
  scope_count: 2
  slug: statable-stats-api-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 66.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.49
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 61.2
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/statable-stats-api/statable-stats-api-2026-10-11T130348.png
security:
- kind: authentication
  name: Statable Stats API Authentication
  slug: statable-stats-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Statable Stats API Domain Security
  slug: statable-stats-api-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Statable Stats API Vulnerability Disclosure
  slug: statable-stats-api-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Statable Stats API Trust Center
  slug: statable-stats-api-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Create goals and funnels and run a funnel report
  slug: statable-stats-api-goals-and-funnels
  url: https://artifacts.apis.io/statable-stats-api/skills/statable-stats-api-goals-and-funnels.md
- name: Manage API keys over HTTP
  slug: statable-stats-api-manage-keys
  url: https://artifacts.apis.io/statable-stats-api/skills/statable-stats-api-manage-keys.md
- name: Query a site's analytics
  slug: statable-stats-api-query-analytics
  url: https://artifacts.apis.io/statable-stats-api/skills/statable-stats-api-query-analytics.md
- name: Register and provision a site without a browser
  slug: statable-stats-api-register-and-provision
  url: https://artifacts.apis.io/statable-stats-api/skills/statable-stats-api-register-and-provision.md
slug: statable-stats-api
tags:
- Analytics
- Web Analytics
- Cookieless
- Privacy
- GDPR
- OpenAPI
- MCP
- llms.txt
- EU-hosted
website: https://statable.com
---
