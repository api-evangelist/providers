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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Agents API from DialNexa — 2 operation(s) for agents.
  name: DialNexa Agents API
  slug: dialnexa-agents-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Batch Calls API from DialNexa — 3 operation(s) for batch calls.
  name: DialNexa Batch Calls API
  slug: dialnexa-batch-calls-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Calls API from DialNexa — 2 operation(s) for calls.
  name: DialNexa Calls API
  slug: dialnexa-calls-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Knowledge Base API from DialNexa — 2 operation(s) for knowledge base.
  name: DialNexa Knowledge Base API
  slug: dialnexa-knowledge-base-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Languages API from DialNexa — 2 operation(s) for languages.
  name: DialNexa Languages API
  slug: dialnexa-languages-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Organization Folders API from DialNexa — 2 operation(s) for organization folders.
  name: DialNexa Organization Folders API
  slug: dialnexa-organization-folders-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Phone Numbers API from DialNexa — 8 operation(s) for phone numbers.
  name: DialNexa Phone Numbers API
  slug: dialnexa-phone-numbers-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Transcribers API from DialNexa — 3 operation(s) for transcribers.
  name: DialNexa Transcribers API
  slug: dialnexa-transcribers-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Voices API from DialNexa — 5 operation(s) for voices.
  name: DialNexa Voices API
  slug: dialnexa-voices-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Webhooks API from DialNexa — 2 operation(s) for webhooks.
  name: DialNexa Webhooks API
  slug: dialnexa-webhooks-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Workflow Leads API from DialNexa — 4 operation(s) for workflow leads.
  name: DialNexa Workflow Leads API
  slug: dialnexa-workflow-leads-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Workflows API from DialNexa — 3 operation(s) for workflows.
  name: DialNexa Workflows API
  slug: dialnexa-workflows-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The LLMs API from DialNexa — 3 operation(s) for llms.
  name: DialNexa LL Ms API
  slug: dialnexa-llms-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Agent Builder API from DialNexa — 7 operation(s) for agent builder.
  name: DialNexa Agent Builder API
  slug: dialnexa-agent-builder-api
- baseURL: https://api.dialnexa.com
  baseurl_source: declared
  description: The Authentication API from DialNexa — 1 operation(s) for authentication.
  name: DialNexa Authentication API
  slug: dialnexa-authentication-api
artifact_total: 26
asyncapis:
- description: ''
  name: Dialnexa Webhooks
  slug: dialnexa-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dialnexa/capabilities/dialnexa-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/dialnexa-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://dialnexa.com/blogs/feed/
- group: auth
  href: https://artifacts.apis.io/dialnexa/security/dialnexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dialnexa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dialnexa/authentication/dialnexa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dialnexa-authentication.yml
- group: other
  href: https://artifacts.apis.io/dialnexa/well-known/dialnexa-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/dialnexa-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/dialnexa/llms/dialnexa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dialnexa-llms.txt
- group: company
  title: ''
  type: Website
  url: https://dialnexa.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dialnexa.com/docs
- group: commercial
  href: https://artifacts.apis.io/dialnexa/plans/dialnexa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dialnexa-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/dialnexa/mcp/dialnexa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dialnexa-mcp.yml
- group: build
  href: https://artifacts.apis.io/dialnexa/mcp/dialnexa-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dialnexa-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dialnexa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/asyncapi/dialnexa-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dialnexa-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dialnexa/well-known/dialnexa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dialnexa-well-known.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/conformance/dialnexa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dialnexa-conformance.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/errors/dialnexa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dialnexa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/lifecycle/dialnexa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dialnexa-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dialnexa/lifecycle/dialnexa-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dialnexa-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/dialnexa/scopes/dialnexa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dialnexa-scopes.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/conventions/dialnexa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dialnexa-conventions.yml
- group: operate
  href: https://artifacts.apis.io/dialnexa/rate-limits/dialnexa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dialnexa-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/dialnexa/packages/dialnexa-packages.yml
  title: ''
  type: Packages
  url: packages/dialnexa-packages.yml
- group: build
  href: https://artifacts.apis.io/dialnexa/packages/dialnexa-packages.yml
  title: ''
  type: SDKs
  url: packages/dialnexa-packages.yml
- group: start
  href: https://artifacts.apis.io/dialnexa/sandbox/dialnexa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dialnexa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dialnexa/data-model/dialnexa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dialnexa-data-model.yml
- group: other
  href: https://artifacts.apis.io/dialnexa/overlays/dialnexa-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dialnexa-api-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://dialnexa.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dialnexa.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://dialnexa.com/docs/api-reference/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dialnexa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dialnexa.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://dialnexa.com/blogs/
- group: start
  title: ''
  type: SignUp
  url: https://app.dialnexa.com/auth/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dialnexa
- group: operate
  title: ''
  type: Support
  url: https://dialnexa.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://dialnexa.com/pricing
- group: commercial
  href: https://artifacts.apis.io/dialnexa/terms/dialnexa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dialnexa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dialnexa/privacy/dialnexa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dialnexa-privacy-policy.yml
created: '2026-08-21'
description: DialNexa is a Voice AI agents platform for sales calls, lead qualification, follow-ups, meeting booking, collections and support workflows, with a strong focus on Indian-market multilingual calling (English, Hindi, Hinglish, Marathi, Kannada, Gujarati, Tamil, Telugu, Bengali and mixed-language calls). The public contract is an OpenAPI 3.0 document of 43 paths and 56 operations served from api.dialnexa.com with bearer authentication. DialNexa publishes an RFC 9727 api-catalog as a proper application/linkset+json document, two llms.txt files (a site index and a 90KB documentation index), an auth.md written explicitly for AI agents and automation systems describing how API keys are provisioned, an official remote MCP server at api.dialnexa.com/v1/mcp (OAuth 2.1 with PKCE, 97 documented tools), and a provider-published Agent Skill served from /.well-known/agent-skills/.
finops:
- has_sources: true
  method: derived
  name: DialNexa Finops
  primary_unit: minute
  service_category: ''
  slug: dialnexa-finops
  template: false
layout: provider
mcp_servers:
- description: Official hosted remote MCP server for the DialNexa Voice AI platform. Implements stateless MCP Streamable HTTP at https://api.dialnexa.com/v1/mcp with OAuth 2.1 (authorization-code + PKCE, workspace s
  name: DialNexa MCP Server
  slug: dialnexa-mcp-server
modified: '2026-10-06'
name: DialNexa
nav: Providers
network: true
overview: 'DialNexa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents API, Batch Calls API, Calls API, and 12 more. Tagged areas include Voice AI, AI Agents, Telephony, Lead Qualification, and Multilingual.


  The DialNexa catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  DialNexa''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: DialNexa Plans Pricing
  plan_count: 5
  slug: dialnexa-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: DialNexa Rate Limits
  slug: dialnexa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: DialNexa API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 13
  slug: dialnexa-rules
scopes:
- name: DialNexa Scopes
  scope_count: 4
  slug: dialnexa-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 17.9
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.27
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.5
    catalog_earned_first_party: 20.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 60.2
    developer_ergonomics: 78.6
    discoverability: 81.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dialnexa/dialnexa-2026-09-02T145252.png
security:
- kind: authentication
  name: DialNexa Authentication
  slug: dialnexa-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: DialNexa Domain Security
  slug: dialnexa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: dialnexa-run-batch-campaign
  slug: dialnexa-run-batch-campaign
- name: dialnexa-trigger-outbound-call
  slug: dialnexa-trigger-outbound-call
slug: dialnexa
tags:
- Voice AI
- AI Agents
- Telephony
- Lead Qualification
- Multilingual
website: https://dialnexa.com
---
