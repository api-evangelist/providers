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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.hirepick.io/api/integrations/zapier/external
  baseurl_source: declared
  description: Add, find and update candidates, record approve/reject decisions, delete candidates, list positions and manage webhook subscriptions (subscribe, unsubscribe, sample events) using a Bearer API key scop
  name: HirePick REST API
  slug: hirepick-io-api
- description: Remote Streamable HTTP MCP server that lets AI assistants such as Claude, ChatGPT and Cursor manage positions, candidates, interviews, CV screening, invite email templates, integrations and support ti
  name: HirePick MCP Server
  slug: hirepick-io-mcp
artifact_total: 21
asyncapis:
- description: ''
  name: Hirepick Io Webhooks
  slug: hirepick-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/hirepick-io/rate-limits/hirepick-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hirepick-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hirepick-io/plans/hirepick-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hirepick-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hirepick-io/rules/hirepick-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hirepick-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hirepick-io/json-ld/hirepick-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hirepick-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hirepick-io/vocabulary/hirepick-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hirepick-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hirepick-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hirepick-io/asyncapi/hirepick-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hirepick-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hirepick-io/data-model/hirepick-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hirepick-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hirepick-io/changelog/hirepick-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hirepick-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/hirepick-io/conventions/hirepick-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hirepick-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hirepick-io/security/hirepick-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hirepick-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hirepick-io/authentication/hirepick-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hirepick-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hirepick-io/scopes/hirepick-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hirepick-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://hirepick.io/docs/api#conventions
- group: design
  href: https://artifacts.apis.io/hirepick-io/lifecycle/hirepick-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hirepick-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hirepick-io/errors/hirepick-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hirepick-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hirepick-io/conformance/hirepick-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hirepick-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/hirepick-io/overlays/hirepick-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hirepick-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hirepick-io/llms/hirepick-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirepick-io-llms.txt
- group: build
  href: https://artifacts.apis.io/hirepick-io/mcp/hirepick-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hirepick-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hirepick-io/mcp/hirepick-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hirepick-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hirepick-io/well-known/hirepick-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirepick-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirepick-io/hosts/hirepick-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hirepick-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hirepick-io/integrations/hirepick-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hirepick-io-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://hirepick.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hirepick.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://hirepick.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://hirepick.io/register
- group: start
  title: ''
  type: SignUp
  url: https://hirepick.io/register
- group: start
  title: ''
  type: Login
  url: https://hirepick.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://hirepick.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirepick.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hirepick.io/terms
- group: auth
  title: ''
  type: Security
  url: https://hirepick.io/security
- group: build
  title: ''
  type: Integrations
  url: https://hirepick.io/integrations
- group: operate
  title: ''
  type: Support
  url: https://hirepick.io/contact
- group: other
  title: ''
  type: X-RefundPolicy
  url: https://hirepick.io/refund-policy
- group: auth
  href: https://artifacts.apis.io/hirepick-io/security/hirepick-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirepick-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hirepick.io/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://hirepick.io/privacy
- group: start
  title: ''
  type: X-MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=io.hirepick
- group: other
  title: ''
  type: X-Zapier
  url: https://zapier.com/apps/hirepick/integrations
- group: auth
  title: ''
  type: X-AICompliance
  url: https://hirepick.io/ai-hiring-compliance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hirepick
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@HirePick-e6q
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.hirepick.io/api/mcp
  - status: 200
    url: https://hirepick.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: HirePick is an AI screening platform for hiring teams, operated by Zyntelo LLC (Dallas, Texas). It scores CVs against role criteria and runs multi-language AI voice interviews, with recordings, transcripts and AI scores reviewed by a person on the hiring team who makes every decision. Developers can build on HirePick through a REST API for candidates, positions and webhook subscriptions (Bearer API keys), real-time webhooks with HMAC signatures, and a remote Streamable HTTP MCP server secured with OAuth 2.1 and PKCE, listed on the Official MCP Registry as io.hirepick/hirepick.
image: https://hirepick.io/favicon.ico
json_schemas:
- name: DeleteCandidatesCandidateidResponse
  property_count: 18
  slug: hirepick-io-delete-candidates-candidateid-response
- name: GetCandidatesResponse
  property_count: 18
  slug: hirepick-io-get-candidates-response
- name: GetCandidatesSearchResponse
  property_count: 17
  slug: hirepick-io-get-candidates-search-response
- name: GetHooksSamplesResponse
  property_count: 19
  slug: hirepick-io-get-hooks-samples-response
- name: PatchCandidatesCandidateidStatusResponse
  property_count: 17
  slug: hirepick-io-patch-candidates-candidateid-status-response
- name: PostCandidatesCandidateidDecisionResponse
  property_count: 17
  slug: hirepick-io-post-candidates-candidateid-decision-response
jsonld:
- class_count: 21
  name: Hirepick Io Context
  property_count: 31
  slug: hirepick-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.hirepick.io over streamable HTTP requiring OAuth; 41 tools listed.
  name: HirePick MCP Server
  slug: hirepick-mcp-server
modified: '2026-12-25'
name: HirePick
nav: Providers
network: true
overview: 'HirePick is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Hiring, Recruiting, AI Interviews, and CV Screening.


  The HirePick catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HirePick''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 38 more developer resources.'
plans:
- name: HirePick Plans Pricing
  plan_count: 4
  slug: hirepick-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 7
  name: HirePick Rate Limits
  slug: hirepick-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: HirePick API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: hirepick-io-rules
scopes:
- name: HirePick Scopes
  scope_count: 1
  slug: hirepick-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 18.8
      score: 42.8
      weight: 0.15
    base: 50.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.11
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 34.2
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 66.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HirePick Authentication
  slug: hirepick-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: HirePick Domain Security
  slug: hirepick-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: HirePick Vulnerability Disclosure
  slug: hirepick-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: add-and-track-candidate
  slug: hirepick-io-add-and-track-candidate
  url: https://artifacts.apis.io/hirepick-io/skills/hirepick-io-add-and-track-candidate.md
- name: manage-webhook-subscriptions
  slug: hirepick-io-manage-webhook-subscriptions
  url: https://artifacts.apis.io/hirepick-io/skills/hirepick-io-manage-webhook-subscriptions.md
- name: review-and-decide
  slug: hirepick-io-review-and-decide
  url: https://artifacts.apis.io/hirepick-io/skills/hirepick-io-review-and-decide.md
slug: hirepick-io
tags:
- Company
- Hiring
- Recruiting
- AI Interviews
- CV Screening
- Human Resources
- MCP
- Webhook
website: https://hirepick.io/
---
