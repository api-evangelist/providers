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
  - rate-limits
  - security
  - sandbox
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 58.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Voicepanel Agentic Access
  operation_count: 34
  slug: voicepanel-agentic-access
  summary_line: 34 operations · 18 acting
api_count: 1
apis:
- description: Remote MCP server over HTTP with OAuth (dynamic client registration) that exposes Voicepanel study design, distribution, response reading and analysis as tools for AI assistants; the same server backs
  name: Voicepanel MCP Server
  slug: voicepanel-mcp
- baseURL: https://app.voicepanel.co
  baseurl_source: declared
  description: The Account API from Voicepanel, for account.
  name: Voicepanel Account API
  slug: voicepanel-account-api
- baseURL: https://app.voicepanel.co
  baseurl_source: declared
  description: The Distributions API from Voicepanel, for distributions.
  name: Voicepanel Distributions API
  slug: voicepanel-distributions-api
- baseURL: https://app.voicepanel.co
  baseurl_source: declared
  description: The Responses API from Voicepanel, for responses.
  name: Voicepanel Responses API
  slug: voicepanel-responses-api
- baseURL: https://app.voicepanel.co
  baseurl_source: declared
  description: The Stimuli API from Voicepanel, for stimuli.
  name: Voicepanel Stimuli API
  slug: voicepanel-stimuli-api
- baseURL: https://app.voicepanel.co
  baseurl_source: declared
  description: The Studies API from Voicepanel, for studies.
  name: Voicepanel Studies API
  slug: voicepanel-studies-api
- baseURL: https://app.voicepanel.co
  baseurl_source: declared
  description: The Webhooks API from Voicepanel, for webhooks.
  name: Voicepanel Webhooks API
  slug: voicepanel-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Voicepanel Webhooks
  slug: voicepanel-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/voicepanel/agentic-access/voicepanel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voicepanel-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/voicepanel/rate-limits/voicepanel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voicepanel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voicepanel/plans/voicepanel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voicepanel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voicepanel/rules/voicepanel-rules.yml
  title: ''
  type: Spectral
  url: rules/voicepanel-rules.yml
- group: design
  href: https://artifacts.apis.io/voicepanel/json-ld/voicepanel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voicepanel-context.jsonld
- group: design
  href: https://artifacts.apis.io/voicepanel/vocabulary/voicepanel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voicepanel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voicepanel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voicepanel/asyncapi/voicepanel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/voicepanel-webhooks.yml
- group: design
  href: https://artifacts.apis.io/voicepanel/data-model/voicepanel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voicepanel-data-model.yml
- group: operate
  href: https://artifacts.apis.io/voicepanel/changelog/voicepanel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voicepanel-changelog.yml
- group: design
  href: https://artifacts.apis.io/voicepanel/conventions/voicepanel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voicepanel-conventions.yml
- group: start
  href: https://artifacts.apis.io/voicepanel/sandbox/voicepanel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/voicepanel-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.voicepanel.com/
- group: auth
  href: https://artifacts.apis.io/voicepanel/security/voicepanel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voicepanel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/voicepanel/scopes/voicepanel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/voicepanel-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.voicepanel.com/
- group: design
  href: https://artifacts.apis.io/voicepanel/lifecycle/voicepanel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voicepanel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voicepanel/errors/voicepanel-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/voicepanel-error-codes.yml
- group: design
  href: https://artifacts.apis.io/voicepanel/errors/voicepanel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voicepanel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voicepanel/conformance/voicepanel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voicepanel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voicepanel/llms/voicepanel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicepanel-llms.txt
- group: build
  href: https://artifacts.apis.io/voicepanel/mcp/voicepanel-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/voicepanel-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/voicepanel/mcp/voicepanel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voicepanel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/voicepanel/well-known/voicepanel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voicepanel-well-known.yml
- group: other
  href: https://artifacts.apis.io/voicepanel/hosts/voicepanel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voicepanel-hosts.yml
- group: build
  href: https://artifacts.apis.io/voicepanel/integrations/voicepanel-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voicepanel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voicepanel/vendors/voicepanel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voicepanel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voicepanel/authentication/voicepanel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voicepanel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voicepanel/security/voicepanel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicepanel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicepanel.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.voicepanel.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://app.voicepanel.co/api/docs
- group: company
  title: ''
  type: Blog
  url: https://www.voicepanel.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.voicepanel.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voicepanel.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voicepanel.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voicepanel.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.voicepanel.com/contact
- group: company
  title: ''
  type: About
  url: https://www.voicepanel.com/about
- group: other
  title: ''
  type: Subprocessors
  url: https://voicepanel.com/privacy/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.voicepanel.com/privacy
created: '2026-12-24'
description: Voicepanel (Voicepanel, Inc., San Francisco) is an AI-native customer research platform that runs AI-moderated voice, video, survey and task-based studies with real participants, recruits from integrated research panels, and analyzes responses into findings and highlight reels. Developers and agents reach the same platform through a Bearer-token REST API (studies, distributions, responses, recordings, stimulus metadata and Standard Webhooks endpoints) and a remote OAuth MCP server used by the official Claude and ChatGPT connectors.
image: https://www.voicepanel.com/images/og-image.png
json_schemas:
- name: DistributionCreateBody
  property_count: 26
  slug: voicepanel-distribution-create-body
- name: DistributionQuotaProgress
  property_count: 2
  slug: voicepanel-distribution-quota-progress
- name: Distribution
  property_count: 39
  slug: voicepanel-distribution
- name: DistributionUpdateBody
  property_count: 26
  slug: voicepanel-distribution-update-body
- name: Response
  property_count: 35
  slug: voicepanel-response
- name: StudyListItem
  property_count: 25
  slug: voicepanel-study-list-item
jsonld:
- class_count: 34
  name: Voicepanel Context
  property_count: 136
  slug: voicepanel-context
layout: provider
mcp_servers:
- description: Official remote MCP server for Voicepanel. Exposes study design, distribution, response reading and analysis as tools; the same server backs the official Voicepanel connectors in the Claude and ChatGP
  name: Voicepanel MCP Server
  slug: voicepanel-mcp-server
modified: '2026-12-24'
name: Voicepanel
nav: Providers
network: true
overview: 'Voicepanel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Distributions API, Responses API, and 4 more. Tagged areas include Company, User Research, Market Research, Surveys, and Voice.


  The Voicepanel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Voicepanel''s developer surface includes changelog, sandbox, authentication, documentation, API reference, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Voicepanel Plans Pricing
  plan_count: 2
  slug: voicepanel-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Voicepanel Rate Limits
  slug: voicepanel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Voicepanel API Rules
  rule_count: 68
  severity_counts:
    error: 55
    hint: 0
    info: 5
    warn: 8
  slug: voicepanel-rules
scopes:
- name: Voicepanel Scopes
  scope_count: 6
  slug: voicepanel-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.24
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 85.1
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Voicepanel Authentication
  slug: voicepanel-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Voicepanel Domain Security
  slug: voicepanel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Voicepanel Trust Center
  slug: voicepanel-trust-center
  summary_line: SOC 2 Type 2, GDPR, HIPAA
skill_count: 4
skills:
- name: voicepanel-export-responses
  slug: voicepanel-export-responses
  url: https://artifacts.apis.io/voicepanel/skills/voicepanel-export-responses.md
- name: voicepanel-monitor-quotas
  slug: voicepanel-monitor-quotas
  url: https://artifacts.apis.io/voicepanel/skills/voicepanel-monitor-quotas.md
- name: voicepanel-run-a-study
  slug: voicepanel-run-a-study
  url: https://artifacts.apis.io/voicepanel/skills/voicepanel-run-a-study.md
- name: voicepanel-webhooks
  slug: voicepanel-webhooks
  url: https://artifacts.apis.io/voicepanel/skills/voicepanel-webhooks.md
slug: voicepanel
tags:
- Company
- User Research
- Market Research
- Surveys
- Voice
- Artificial Intelligence
- MCP
- Webhook
website: https://voicepanel.com
---
