---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 175
  human_in_the_loop: 5
  name: Noveum Agentic Access
  operation_count: 394
  slug: noveum-ai-agentic-access
  summary_line: 394 operations · 175 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://noveum.ai/api/v1
  baseurl_source: declared
  description: REST API for tracing, evaluating and testing AI agents on the Noveum platform - traces and telemetry, projects, datasets, scorers, ETL and eval jobs, NovaPilot reports, and NovaSynth voice and chat ag
  name: Noveum API
  slug: noveum-api
- description: Official remote MCP server (Streamable HTTP) exposing a curated core of tools generated from the Noveum OpenAPI, plus noveum:// resources and workflow prompts; authenticated with OAuth 2.1 or a Bearer
  name: Noveum MCP Server
  slug: noveum-mcp-server
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/noveum-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/noveum-ai/agentic-access/noveum-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noveum-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/noveum-ai/rules/noveum-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/noveum-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/noveum-ai/json-ld/noveum-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/noveum-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/noveum-ai/vocabulary/noveum-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/noveum-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/noveum-ai/data-model/noveum-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/noveum-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/noveum-ai/conventions/noveum-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/noveum-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/noveum-ai/conventions/noveum-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/noveum-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/noveum-ai/scopes/noveum-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/noveum-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/noveum-ai/errors/noveum-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/noveum-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/noveum-ai/errors/noveum-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/noveum-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/noveum-ai/conformance/noveum-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noveum-ai-conformance.yml
- group: build
  href: https://artifacts.apis.io/noveum-ai/mcp/noveum-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/noveum-ai-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/noveum-ai/integrations/noveum-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/noveum-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/noveum-ai/packages/noveum-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/noveum-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/noveum-ai/packages/noveum-ai-packages.yml
  title: ''
  type: Packages
  url: packages/noveum-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/noveum-ai/authentication/noveum-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noveum-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/noveum-ai/mcp/noveum-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/noveum-ai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/noveum-ai/plans/noveum-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noveum-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/noveum-ai/llms/noveum-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noveum-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/noveum-ai/well-known/noveum-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noveum-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/noveum-ai/hosts/noveum-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noveum-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noveum.ai/en/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://noveum.ai/auth/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noveum.ai/en/legal/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://noveum.ai/en/changelog
- group: auth
  href: https://artifacts.apis.io/noveum-ai/security/noveum-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noveum-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noveum.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://noveum.ai/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://noveum.ai/api/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Noveum
- group: start
  title: ''
  type: GettingStarted
  url: https://noveum.ai/en/docs/getting-started/quick-setup
- group: commercial
  title: ''
  type: Pricing
  url: https://noveum.ai/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://noveum.ai/en/blog
- group: operate
  title: ''
  type: Support
  url: https://noveum.ai/en/contact
- group: commercial
  href: https://artifacts.apis.io/noveum-ai/terms/noveum-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noveum-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noveum-ai/privacy/noveum-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noveum-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noveum-ai/eligibility/noveum-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noveum-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/noveum-ai/ai-preferences/noveum-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/noveum-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/noveum-ai/data-license/noveum-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noveum-ai-data-license.yml
created: '2026-10-30'
description: Noveum.ai provides a closed-loop AI agent evaluation platform that captures, evaluates, and acts on evidence from production AI agents. It offers trace ingestion, scoring, debugging, and recommendation tools across chat, workflow, and voice agents, supporting enterprise on‑prem and cloud deployments with security compliance such as SOC 2 Type II and GDPR.
image: https://noveum.ai/api/og/card?f=home&l=en
json_schemas:
- name: NovaSynthAgentConfig
  property_count: 21
  slug: noveum-ai-nova-synth-agent-config
- name: NovaSynthAgentEndpoint
  property_count: 26
  slug: noveum-ai-nova-synth-agent-endpoint
- name: NovaSynthBatchRun
  property_count: 32
  slug: noveum-ai-nova-synth-batch-run
- name: NovaSynthPersona
  property_count: 39
  slug: noveum-ai-nova-synth-persona
- name: NovaSynthReportData
  property_count: 9
  slug: noveum-ai-nova-synth-report-data
- name: NovaSynthScenario
  property_count: 18
  slug: noveum-ai-nova-synth-scenario
jsonld:
- class_count: 20
  name: Noveum Ai Context
  property_count: 170
  slug: noveum-ai-context
layout: provider
mcp_servers:
- description: Official remote MCP server for Noveum (Streamable HTTP). Exposes a curated core of tools generated from the live Noveum OpenAPI spec (workspace, traces, datasets, ETL, evaluations, NovaPilot, NovaSynt
  name: Noveum MCP server
  slug: noveum-mcp-server
modified: '2026-12-22'
name: Noveum
nav: Providers
network: true
overview: 'Noveum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Artificial Intelligence, Evaluation, Observability, and Enterprise.


  The Noveum catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Noveum''s developer surface includes authentication, signup flow, changelog, documentation, API reference, getting-started guide, pricing, and 33 more developer resources.'
plans:
- name: Noveum Plans Pricing
  plan_count: 6
  slug: noveum-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Noveum Rate Limits
  slug: noveum-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Noveum API Rules
  rule_count: 52
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 19
  slug: noveum-ai-rules
scopes:
- name: Noveum Scopes
  scope_count: 3
  slug: noveum-ai-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.39
  coverage:
    artifact_dirs: 31
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 29.6
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/noveum-ai/noveum-ai-2026-11-03T140337.png
security:
- kind: authentication
  name: Noveum Authentication
  slug: noveum-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Noveum Domain Security
  slug: noveum-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: noveum-build-evaluation-dataset
  slug: noveum-ai-build-evaluation-dataset
  url: https://artifacts.apis.io/noveum-ai/skills/noveum-ai-build-evaluation-dataset.md
- name: noveum-run-evaluation-job
  slug: noveum-ai-run-evaluation-job
  url: https://artifacts.apis.io/noveum-ai/skills/noveum-ai-run-evaluation-job.md
slug: noveum-ai
tags:
- Company
- Artificial Intelligence
- Evaluation
- Observability
- Enterprise
website: https://noveum.ai/
---
