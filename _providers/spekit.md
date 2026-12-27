---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Spekit Agentic Access
  operation_count: 5
  slug: spekit-agentic-access
  summary_line: 5 operations
api_count: 2
apis:
- baseURL: https://api.spekit.co
  baseurl_source: declared
  description: The Searches API from Spekit — 1 operation(s) for searches.
  name: Spekit Searches API
  phrasing_intents:
  - id: v1_analytics_searches_list
    intent: List all searches
    question: Who triggered each search and what keyword did they use?
  phrasing_ops: 1
  slug: spekit-searches-api
- baseURL: https://api.spekit.co
  baseurl_source: declared
  description: The Spek Reactions API from Spekit — 1 operation(s) for spek reactions.
  name: Spekit Spek Reactions API
  phrasing_intents:
  - id: v1_analytics_speks_reactions_list
    intent: List reactions on speks
    question: Who reacted on which speks and when?
  phrasing_ops: 1
  slug: spekit-spek-reactions-api
- baseURL: https://api.spekit.co
  baseurl_source: declared
  description: The Spek Views API from Spekit — 1 operation(s) for spek views.
  name: Spekit Spek Views API
  phrasing_intents:
  - id: v1_analytics_speks_views_list
    intent: List views made on speks
    question: Who viewed my speks and when?
  phrasing_ops: 1
  slug: spekit-spek-views-api
- baseURL: https://api.spekit.co
  baseurl_source: declared
  description: The User Activities API from Spekit — 1 operation(s) for user activities.
  name: Spekit User Activities API
  phrasing_intents:
  - id: v1_analytics_user_activities_list
    intent: List users by activity type
    question: Which users created topics on Spekit?
  phrasing_ops: 1
  slug: spekit-user-activities-api
- baseURL: https://api.spekit.co
  baseurl_source: declared
  description: The Users API from Spekit — 1 operation(s) for users.
  name: Spekit Users API
  phrasing_intents:
  - id: v1_users_list
    intent: List all users in the organization
    question: Who are all the users in my organization?
  phrasing_ops: 1
  slug: spekit-users-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/spekit/agentic-access/spekit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spekit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spekit/authentication/spekit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spekit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://spekit.com
- group: agent
  href: https://artifacts.apis.io/spekit/mcp/spekit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spekit-mcp.yml
- group: design
  href: https://artifacts.apis.io/spekit/lifecycle/spekit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spekit-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spekit.com
- group: design
  href: https://artifacts.apis.io/spekit/conformance/spekit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spekit-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.spekit.com/security
- group: auth
  href: https://artifacts.apis.io/spekit/security/spekit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spekit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spekit/security/spekit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spekit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/spekit/llms/spekit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spekit-llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://www.spekit.com/platform/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.spekit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spekit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.spekit.co/signup
- group: start
  title: ''
  type: Login
  url: https://app.spekit.co
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.spekit.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spekit.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spekit.com/legal/msa
- group: docs
  href: https://artifacts.apis.io/spekit/openapi/_original/spekit-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/spekit-openapi.yml
- group: other
  href: https://artifacts.apis.io/spekit/overlays/spekit-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spekit-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/spekit/mcp/spekit-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/spekit-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/spekit/scopes/spekit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spekit-scopes.yml
- group: design
  href: https://artifacts.apis.io/spekit/conventions/spekit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spekit-conventions.yml
- group: design
  href: https://artifacts.apis.io/spekit/errors/spekit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spekit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spekit/data-model/spekit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spekit-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spekit/rate-limits/spekit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spekit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spekit/plans/spekit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spekit-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/spekit/packages/spekit-packages.yml
  title: ''
  type: Packages
  url: packages/spekit-packages.yml
- group: agent
  href: https://artifacts.apis.io/spekit/well-known/spekit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spekit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/spekit/security/spekit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spekit-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.spekit.com/vulnerability-disclosure-program
- group: agent
  href: https://artifacts.apis.io/spekit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.spekit.co/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://help.spekit.com/hc/en-us/articles/31041891807643-Spekit-API-Overview
- group: docs
  title: ''
  type: APIReference
  url: https://api.spekit.co/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.spekit.com/hc/en-us/articles/53977808268699-Spekit-MCP-Overview-Setup
- group: operate
  title: ''
  type: Support
  url: https://help.spekit.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spekit-co
- group: commercial
  title: ''
  type: License
  url: https://www.spekit.com/legal/api-license-agreement
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.spekit.com/legal/spekit-acceptable-use-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.spekit.com/contact
- group: commercial
  href: https://artifacts.apis.io/spekit/terms/spekit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spekit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spekit/privacy/spekit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spekit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spekit/compliance/spekit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spekit-compliance.yml
- group: other
  href: https://artifacts.apis.io/spekit/eligibility/spekit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spekit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spekit/ai-preferences/spekit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spekit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spekit/data-license/spekit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spekit-data-license.yml
created: '2026-07-17'
description: 'Spekit is an AI-powered revenue enablement platform for B2B sales teams, delivering coaching, content, and deal intelligence inside rep workflows. Its GTM Knowledge Engine keeps governed go-to-market knowledge accurate and on-brand, pairs agentic coaching (the AI Sidekick) with unified deal context from Salesforce, Gong, and email, and generates personalized buyer experiences such as automated deal rooms. Spekit exposes its governed knowledge to AI agents over the Model Context Protocol (MCP) so any LLM or MCP-enabled tool always has the latest content. It is SOC 2 Type II audited and integrates across Salesforce, Slack, Gmail, Outlook, HubSpot, and major SSO providers. Spekit ships two independent programmatic surfaces that do not overlap: a read-only REST API at api.spekit.co, published as OpenAPI 3.0.3 and rendered in Swagger UI, returning users, searches, Spek views and reactions, and a 21-type activity feed for BI and enablement-ROI reporting; and a remote MCP connector
  at mcp.spekit.co/mcp with 19 read and write tools over governed content, secured by OAuth 2.0 authorization code with PKCE and dynamic client registration. Surfaced as a portfolio company of Craft Ventures, Felicis, and Foundry Group and enriched by the API Evangelist pipeline.'
finops:
- has_sources: true
  method: derived
  name: Spekit Finops
  primary_unit: ''
  service_category: ''
  slug: spekit-finops
  template: true
image: https://cdn.prod.website-files.com/67928cf7ed419b596caac76b/6a307193f0dd93f6607b0971_OpenGraphImage_2026.jpg
layout: provider
mcp_servers:
- description: The Spekit MCP connector exposes governed Spekit GTM content — Speks, topics, templates, companies and Deal Rooms — to any AI tool that supports a custom MCP connector by URL with dynamic client regis
  name: Spekit MCP Server
  slug: spekit
modified: '2026-09-16'
name: Spekit
nav: Providers
network: true
overview: 'Spekit publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Searches API, Spek Reactions API, Spek Views API, and 2 more. Tagged areas include Company, Software-as-a-Service, Sales Enablement, Revenue Enablement, and Digital Adoption.


  The Spekit catalog on APIs.io includes 1 Spectral governance ruleset.


  Spekit''s developer surface includes authentication, engineering blog, pricing, signup flow, documentation, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: Spekit Plans Pricing
  plan_count: 3
  slug: spekit-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Spekit Rate Limits
  slug: spekit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Spekit API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: spekit-rules
scopes:
- name: Spekit Scopes
  scope_count: 4
  slug: spekit-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 55.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.82
  coverage:
    artifact_dirs: 38
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 47.1
    developer_ergonomics: 57.6
    discoverability: 71.7
    operational_transparency: 47.6
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/spekit/spekit-2026-08-17T082023.png
security:
- kind: authentication
  name: Spekit Authentication
  slug: spekit-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Spekit Domain Security
  slug: spekit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spekit Vulnerability Disclosure
  slug: spekit-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Spekit Trust Center
  slug: spekit-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Audit Spekit API token lifecycle
  slug: spekit-api-token-audit
  url: https://artifacts.apis.io/spekit/skills/spekit-api-token-audit.md
- name: Pull Spekit enablement analytics
  slug: spekit-enablement-analytics-pull
  url: https://artifacts.apis.io/spekit/skills/spekit-enablement-analytics-pull.md
- name: Work with governed Spekit content over MCP
  slug: spekit-mcp-governed-content
  url: https://artifacts.apis.io/spekit/skills/spekit-mcp-governed-content.md
slug: spekit
tags:
- Company
- Software-as-a-Service
- Sales Enablement
- Revenue Enablement
- Digital Adoption
- Knowledge Management
- MCP
- Artificial Intelligence
- Analytics
- Sales
- Content Management
- Agents
- OAuth
- Authentication
website: https://spekit.com
---
