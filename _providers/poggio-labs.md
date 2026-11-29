---
access_model:
  confidence: high
  label: Free 14-day trial, then $49/user/month
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - https://poggio.io/pricing
  - plans/poggio-labs-plans-pricing.yml
  - authentication
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Poggio Labs Agentic Access
  operation_count: 36
  slug: poggio-labs-agentic-access
  summary_line: 36 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Versioned REST API (v2) exposing Poggio account intelligence, context search, account digests, the superagent chat, Salesforce account-plan writeback, and third-party integration registration. Secured
  name: Poggio REST API v2
  slug: poggio-rest-api-v2
- description: Hosted, remote Model Context Protocol server exposing Poggio account intelligence to AI clients — search and fetch account intelligence documents, create or recreate accounts, and query the Poggio ass
  name: Poggio MCP Server
  slug: poggio-mcp-server
- description: 'Stateless Streamable HTTP MCP service shipped with Goalkeeper, exposing 11 tools for creating and reading goals, appending status/health/evaluation reports, and managing labels. Supports MCP protocol '
  name: Goalkeeper MCP Server
  slug: goalkeeper-mcp-server
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: Scoped credentials owned by an organization and user.
  name: Poggio Labs API Tokens API
  slug: poggio-labs-api-tokens-api
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: User session lifecycle.
  name: Poggio Labs Authentication API
  slug: poggio-labs-authentication-api
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: Organization goals and their label taxonomy.
  name: Poggio Labs Goals API
  slug: poggio-labs-goals-api
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: Organization membership and active organization selection.
  name: Poggio Labs Organizations API
  slug: poggio-labs-organizations-api
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: Service status endpoints.
  name: Poggio Labs System API
  slug: poggio-labs-system-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/poggio-labs/capabilities/poggio-labs-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/poggio-labs-capability-edges.yml
- group: commercial
  title: ''
  type: License
  url: https://github.com/poggiolabs/goalkeeper/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/poggio-labs/agentic-access/poggio-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poggio-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/poggio-labs/security/poggio-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/poggio-labs-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://poggio.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://poggio.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://poggio.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://poggio.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://poggio.io/docs
- group: company
  title: ''
  type: Blog
  url: https://poggio.io/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://poggio.io/pricing
- group: start
  title: ''
  type: Login
  url: https://poggio.io/app/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://poggio.io/app/sign-up
- group: operate
  title: ''
  type: Support
  url: mailto:hello@poggio.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://poggio.io/docs/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poggio.io/docs/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.poggio.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.poggio.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/poggiolabs
- group: agent
  href: https://artifacts.apis.io/poggio-labs/mcp/poggio-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poggio-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poggio-labs/llms/poggio-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poggio-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/poggio-labs/well-known/poggio-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poggio-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/poggio-labs/authentication/poggio-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poggio-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/conventions/poggio-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poggio-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/lifecycle/poggio-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poggio-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/conformance/poggio-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poggio-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/poggio-labs/security/poggio-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poggio-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/poggio-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/poggio-labs/plans/poggio-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poggio-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/poggio-labs/rate-limits/poggio-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poggio-labs-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/poggio-labs/packages/poggio-labs-packages.yml
  title: ''
  type: Packages
  url: packages/poggio-labs-packages.yml
- group: docs
  href: https://artifacts.apis.io/poggio-labs/openapi/_original/poggio-labs-goalkeeper-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/poggio-labs-goalkeeper-openapi.json
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/poggiolabs/goalkeeper
- group: design
  href: https://artifacts.apis.io/poggio-labs/conventions/poggio-labs-goalkeeper-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/poggio-labs-goalkeeper-conventions.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/errors/poggio-labs-goalkeeper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poggio-labs-goalkeeper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/data-model/poggio-labs-goalkeeper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poggio-labs-goalkeeper-data-model.yml
- group: operate
  href: https://artifacts.apis.io/poggio-labs/changelog/poggio-labs-goalkeeper-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poggio-labs-goalkeeper-changelog.yml
- group: auth
  href: https://artifacts.apis.io/poggio-labs/scopes/poggio-labs-goalkeeper-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/poggio-labs-goalkeeper-scopes.yml
- group: build
  href: https://artifacts.apis.io/poggio-labs/mcp/poggio-labs-goalkeeper-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/poggio-labs-goalkeeper-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/poggio-labs/overlays/poggio-labs-goalkeeper-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/poggio-labs-goalkeeper-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/poggio-labs/terms/poggio-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/poggio-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/poggio-labs/privacy/poggio-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/poggio-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/poggio-labs/eligibility/poggio-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/poggio-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/poggio-labs/ai-preferences/poggio-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/poggio-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/poggio-labs/data-license/poggio-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/poggio-labs-data-license.yml
created: '2026-07-17'
description: Poggio (Poggio Labs) is an AI revenue intelligence platform for enterprise sales teams — a "Revenue Superagent" that unlocks Salesforce investment by combining deep-research AI agents with a unified context engine connecting CRM, call recordings (Gong), documents, and real-time web intelligence to arm sellers with always-current account knowledge, prioritization, relationship maps, and automated account plans. Poggio exposes its intelligence programmatically through a versioned REST API (v2) and a hosted Model Context Protocol (MCP) server, both secured with OAuth 2.0 (authorization code, client credentials, refresh token) and dynamic client registration, plus native Slack, Salesforce/Agentforce, Highspot, and Gong integrations. Poggio Labs also ships Goalkeeper, an Apache-2.0 self-hosted "durable goals" service for teams of people and AI agents, with its own OpenAPI 3.1 REST API and a stateless Streamable HTTP MCP server distributed as container images. Backed by Accel.
finops:
- has_sources: true
  method: derived
  name: Poggio Labs Finops
  primary_unit: user
  service_category: ''
  slug: poggio-labs-finops
  template: false
image: https://poggio.io/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.poggio.io over HTTP requiring OAuth; 5 tools listed.
  name: Poggio Labs MCP Server
  slug: poggio
modified: '2026-09-16'
name: Poggio Labs
nav: Providers
network: true
overview: 'Poggio Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Tokens API, Authentication API, Goals API, and 5 more. Tagged areas include Company, Artificial Intelligence, Revenue Intelligence, Sales, and Account Intelligence.


  The Poggio Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Poggio Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 38 more developer resources.'
plans:
- name: Poggio Labs Plans Pricing
  plan_count: 3
  slug: poggio-labs-plans-pricing
- name: Poggio Labs Price Estimates
  plan_count: 0
  slug: poggio-labs-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Poggio Labs Rate Limits
  slug: poggio-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Poggio Labs API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 9
    warn: 6
  slug: poggio-labs-rules
scopes:
- name: Poggio Labs Goalkeeper Scopes
  scope_count: 6
  slug: poggio-labs-goalkeeper-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.79
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 50.0
    developer_ergonomics: 58.9
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 58.8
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
    score: 26.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/poggio-labs/poggio-labs-2026-08-17T081318.png
security:
- kind: authentication
  name: Poggio Labs Authentication
  slug: poggio-labs-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Poggio Labs Domain Security
  slug: poggio-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Poggio Labs Trust Center
  slug: poggio-labs-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Research a company account with Poggio
  slug: poggio-labs-account-intelligence
- name: Track a durable goal with Goalkeeper
  slug: poggio-labs-goalkeeper-durable-goals
- name: Write a Salesforce account plan with Poggio
  slug: poggio-labs-salesforce-account-plan
slug: poggio-labs
tags:
- Company
- Artificial Intelligence
- Revenue Intelligence
- Sales
- Account Intelligence
- CRM
- Salesforce
- MCP
- AI Agents
- Enterprise
- Open Source
- Goals
- Gong
- Slack
- Revenue
- Automation
website: https://poggio.io/
---
