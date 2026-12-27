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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Semrush Agentic Access
  operation_count: 6
  slug: semrush-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.semrush.com
  baseurl_source: declared
  description: The Hermes Partner API API from Semrush — 4 operation(s) for hermes partner api.
  name: Semrush Hermes Partner API
  phrasing_intents:
  - id: getApisV4HermesV0Subscriptions
    intent: List Hermes subscriptions
    question: Which Hermes subscriptions are available to my partner account?
  - id: getApisV4HermesV0UserByUserIdSubscriptionById
    intent: Check a user's subscription status
    question: Is a specific user subscribed to a Hermes plan?
  - id: postApisV4HermesV0Event
    intent: Send a Hermes notification
    question: How do I send a notification to a user through Hermes?
  - id: getApisV4HermesV0EventById
    intent: Check a Hermes notification's status
    question: Has a Hermes notification been delivered?
  phrasing_ops: 4
  slug: semrush-hermes-partner-api-api
- baseURL: https://api.semrush.com
  baseurl_source: declared
  description: The JWT Issuer API from Semrush — 1 operation(s) for jwt issuer.
  name: Semrush JWT Issuer API
  phrasing_intents:
  - id: postAppCenterApiV2JwtToken
    intent: Get an API access token
    question: How do I get a JWT to call the Semrush API?
  phrasing_ops: 1
  slug: semrush-jwt-issuer-api
- baseURL: https://api.semrush.com
  baseurl_source: declared
  description: The Partner Service API from Semrush — 1 operation(s) for partner service.
  name: Semrush Partner Service API
  phrasing_intents:
  - id: postApisV4AppCenterV2PartnerViewerStatus
    intent: Check a user's app viewer status
    question: Is a given user a viewer of my app?
  phrasing_ops: 1
  slug: semrush-partner-service-api
- description: Semrush's first-party hosted Model Context Protocol server. Streamable HTTP transport only, OAuth-gated with the single scope mcp.access, and metered against the same API unit balance as the REST APIs
  name: Semrush MCP
  slug: semrush-mcp
artifact_total: 23
collections:
- collection_type: open
  name: Semrush Hermes Partner API API
  slug: open-semrush-hermes-partner-api-api
- collection_type: open
  name: Semrush Hermes Partner API JWT Issuer API
  slug: open-semrush-jwt-issuer-api
- collection_type: open
  name: Semrush Hermes Partner API Partner Service API
  slug: open-semrush-partner-service-api
- collection_type: open
  name: Semrush
  slug: open-semrush
common:
- group: company
  title: ''
  type: Website
  url: https://www.semrush.com/
- group: agent
  href: https://artifacts.apis.io/semrush/agentic-access/semrush-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/semrush-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/semrush/security/semrush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semrush-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/semrush/security/semrush-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/semrush-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/semrush/security/semrush-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/semrush-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/semrush/security/semrush-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/semrush-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/semrush/security/semrush-trust-center.yml
  title: ''
  type: Compliance
  url: security/semrush-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/semrush/authentication/semrush-authentication.yml
  title: ''
  type: Authentication
  url: authentication/semrush-authentication.yml
- group: auth
  href: https://artifacts.apis.io/semrush/scopes/semrush-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/semrush-scopes.yml
- group: design
  href: https://artifacts.apis.io/semrush/conventions/semrush-conventions.yml
  title: ''
  type: Conventions
  url: conventions/semrush-conventions.yml
- group: design
  href: https://artifacts.apis.io/semrush/errors/semrush-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/semrush-problem-types.yml
- group: design
  href: https://artifacts.apis.io/semrush/lifecycle/semrush-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/semrush-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/semrush/lifecycle/semrush-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/semrush-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/semrush/conformance/semrush-conformance.yml
  title: ''
  type: Conformance
  url: conformance/semrush-conformance.yml
- group: operate
  href: https://artifacts.apis.io/semrush/changelog/semrush-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/semrush-changelog.yml
- group: design
  href: https://artifacts.apis.io/semrush/components/semrush-components.yml
  title: ''
  type: Components
  url: components/semrush-components.yml
- group: design
  href: https://artifacts.apis.io/semrush/data-model/semrush-data-model.yml
  title: ''
  type: DataModel
  url: data-model/semrush-data-model.yml
- group: build
  href: https://artifacts.apis.io/semrush/packages/semrush-packages.yml
  title: ''
  type: Packages
  url: packages/semrush-packages.yml
- group: agent
  href: https://artifacts.apis.io/semrush/well-known/semrush-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/semrush-well-known.yml
- group: agent
  href: https://artifacts.apis.io/semrush/mcp/semrush-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/semrush-mcp.yml
- group: build
  href: https://artifacts.apis.io/semrush/mcp/semrush-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/semrush-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/semrush/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/semrush/llms/semrush-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semrush-llms.txt
- group: commercial
  href: https://artifacts.apis.io/semrush/plans/semrush-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semrush-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/semrush/rate-limits/semrush-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/semrush-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/semrush/finops/semrush-finops.yml
  title: ''
  type: FinOps
  url: finops/semrush-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.semrush.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.semrush.com/api/v4/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.semrush.com/api/v4/seo/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.semrush.com/api/v4/get-started/quick-start/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.semrush.com/prices/
- group: start
  title: ''
  type: Signup
  url: https://www.semrush.com/signup/
- group: operate
  title: ''
  type: Support
  url: https://www.semrush.com/kb/
- group: company
  title: ''
  type: Blog
  url: https://www.semrush.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.semrush.com/company/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.semrush.com/company/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/semrush
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/semrush
- group: commercial
  href: https://artifacts.apis.io/semrush/terms/semrush-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/semrush-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/semrush/privacy/semrush-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/semrush-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/semrush/compliance/semrush-compliance.yml
  title: ''
  type: Attestations
  url: compliance/semrush-compliance.yml
- group: other
  href: https://artifacts.apis.io/semrush/eligibility/semrush-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/semrush-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/semrush/ai-preferences/semrush-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/semrush-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/semrush/data-license/semrush-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/semrush-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/semrush/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/semrush/semrush-antigravity-plugin
created: '2024-11-14'
description: SEMrush is an all-in-one digital marketing tool that helps businesses improve their online visibility and attract more customers. This powerful software provides a range of tools and features for keyword research, website analysis, competitive analysis, and more. With SEMrush, businesses can track their online rankings, discover new keywords to target, analyze their competitors' strategies, and optimize their website for better search engine performance.
finops:
- has_sources: true
  method: derived
  name: Semrush Finops
  primary_unit: account
  service_category: ''
  slug: semrush-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/semrush.png
layout: provider
mcp_servers:
- description: Semrush ships a first-party, hosted MCP server that exposes its public API data to AI agents over streamable HTTP. Per the provider's own documentation the server fronts the Trends API (subject to the
  name: Semrush MCP
  slug: semrush-mcp
modified: '2026-09-16'
name: Semrush
nav: Providers
network: true
overview: 'Semrush publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Hermes Partner API, JWT Issuer API, Partner Service API, and 1 more. Tagged areas include Data, Search Engines, SEO, Marketing, and Marketing Intelligence.


  The Semrush catalog on APIs.io includes 1 Spectral governance ruleset.


  Semrush''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Semrush Plans Pricing
  plan_count: 13
  slug: semrush-plans-pricing
- name: Semrush Price Estimates
  plan_count: 0
  slug: semrush-price-estimates
random_paper: 15
rate_limits:
- limit_count: 13
  name: Semrush Rate Limits
  slug: semrush-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Semrush API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 1
  slug: semrush-rules
scopes:
- name: Semrush Scopes
  scope_count: 1
  slug: semrush-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 70.7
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
    base: 66.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.7
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 61.5
    developer_ergonomics: 58.7
    discoverability: 75.0
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 70.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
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
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/semrush/semrush-2026-06-20T193655.png
security:
- kind: authentication
  name: Semrush Authentication
  slug: semrush-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Semrush Domain Security
  slug: semrush-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Semrush Vulnerability Disclosure
  slug: semrush-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Semrush Trust Center
  slug: semrush-trust-center
  summary_line: PCI DSS, GDPR, CCPA, LGPD
skill_count: 3
skills:
- name: semrush-app-center-partner-integration
  slug: semrush-app-center-partner-integration
  url: https://artifacts.apis.io/semrush/skills/semrush-app-center-partner-integration.md
- name: semrush-backlink-profile-audit
  slug: semrush-backlink-profile-audit
  url: https://artifacts.apis.io/semrush/skills/semrush-backlink-profile-audit.md
- name: semrush-connect-mcp
  slug: semrush-connect-mcp
  url: https://artifacts.apis.io/semrush/skills/semrush-connect-mcp.md
slug: semrush
tags:
- Data
- Search Engines
- SEO
- Marketing
- Marketing Intelligence
- Content Marketing
- Advertising
- Competitive Intelligence
- Keyword Research
- Backlinks
- Rank Tracking
- AI Search Visibility
- Local SEO
- MCP
website: https://www.semrush.com/
---
