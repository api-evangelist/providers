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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.citemetric.io/api/v1
  baseurl_source: declared
  description: 'REST API (v1) for Citemetric projects ("dossiers"): list projects and their scores, check a text or page for AI citability, follow check tasks, launch and read weekly AI citation measurements, launch '
  name: Citemetric REST API
  slug: citemetric-rest-api
- description: Remote MCP server at https://app.citemetric.io/mcp over Streamable HTTP (protocol versions 2025-03-26 to 2025-11-25), exposing ten documented tools that mirror the REST API operations, authenticated w
  name: Citemetric MCP Server
  slug: citemetric-mcp-server
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/citemetric-io/rate-limits/citemetric-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citemetric-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citemetric-io/plans/citemetric-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citemetric-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/citemetric-io/rules/citemetric-io-rules.yml
  title: ''
  type: Spectral
  url: rules/citemetric-io-rules.yml
- group: design
  href: https://artifacts.apis.io/citemetric-io/json-ld/citemetric-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citemetric-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/citemetric-io/vocabulary/citemetric-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citemetric-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/citemetric-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/citemetric-io/data-model/citemetric-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citemetric-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/citemetric-io/changelog/citemetric-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/citemetric-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/citemetric-io/conventions/citemetric-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/citemetric-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/citemetric-io/sandbox/citemetric-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/citemetric-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/citemetric-io/authentication/citemetric-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citemetric-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/citemetric-io/lifecycle/citemetric-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/citemetric-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/citemetric-io/errors/citemetric-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citemetric-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/citemetric-io/conformance/citemetric-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citemetric-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/citemetric-io/llms/citemetric-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citemetric-io-llms.txt
- group: build
  href: https://artifacts.apis.io/citemetric-io/mcp/citemetric-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/citemetric-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/citemetric-io/mcp/citemetric-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/citemetric-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/citemetric-io/hosts/citemetric-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/citemetric-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/citemetric-io/integrations/citemetric-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/citemetric-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/citemetric-io/security/citemetric-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citemetric-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citemetric.io/
- group: docs
  title: ''
  type: Documentation
  url: https://citemetric.io/en/api.html
- group: commercial
  title: ''
  type: Pricing
  url: https://citemetric.io/en/#formules
- group: start
  title: ''
  type: Login
  url: https://app.citemetric.io/?lang=en&connexion=1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citemetric.io/en/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citemetric.io/en/privacy.html
- group: other
  title: ''
  type: Subprocessors
  url: https://citemetric.io/en/dpa.html
- group: other
  title: ''
  type: DataResidency
  url: https://citemetric.io/en/dpa.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://citemetric.io/en/privacy.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://citemetric.io/en/privacy.html
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.citemetric.io/mcp
  - status: 200
    url: https://citemetric.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Citemetric is a French online GEO (Generative Engine Optimization) software published by SEENOAD (Paris). It scores content out of 100 for its likelihood of being cited by AI engines before publication, and measures every week whether a brand is cited by AI engines such as ChatGPT, Google AI Mode, AI Overviews, Gemini, Bing, Perplexity, Claude, Meta AI, Grok and DeepSeek, with a 95% Wilson confidence interval on each figure. Pro and Agency plans include a REST API and a remote MCP server (Streamable HTTP) authenticated with a cm_ Bearer key.
image: https://citemetric.io/marque/citemetric-partage.png
json_schemas:
- name: GetTachesTacheidResponse
  property_count: 5
  slug: citemetric-io-get-taches-tacheid-response
- name: PostDossiersIdMesuresRequest
  property_count: 1
  slug: citemetric-io-post-dossiers-id-mesures-request
- name: PostDossiersIdRapportsEtudeRequest
  property_count: 1
  slug: citemetric-io-post-dossiers-id-rapports-etude-request
- name: PostDossiersIdVerificationsRequest
  property_count: 4
  slug: citemetric-io-post-dossiers-id-verifications-request
- name: PostDossiersIdVerificationsResponse
  property_count: 2
  slug: citemetric-io-post-dossiers-id-verifications-response
jsonld:
- class_count: 6
  name: Citemetric Io Context
  property_count: 11
  slug: citemetric-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.citemetric.io over streamable HTTP requiring an API key; 10 tools listed.
  name: Citemetric MCP Server
  slug: citemetric-mcp-server
modified: '2026-12-24'
name: Citemetric
nav: Providers
network: true
overview: 'Citemetric is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Geo, Generative Engine Optimization, AI Visibility, and SEO.


  The Citemetric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Citemetric''s developer surface includes changelog, sandbox, authentication, documentation, pricing, and 25 more developer resources.'
plans:
- name: Citemetric Plans Pricing
  plan_count: 5
  slug: citemetric-io-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Citemetric Rate Limits
  slug: citemetric-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Citemetric API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: citemetric-io-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 15.1
      score: 38.0
      weight: 0.15
    base: 42.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.04
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 42.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Citemetric Authentication
  slug: citemetric-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Citemetric Domain Security
  slug: citemetric-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: check-content-citability
  slug: citemetric-io-check-content-citability
  url: https://artifacts.apis.io/citemetric-io/skills/citemetric-io-check-content-citability.md
- name: measure-brand-citations
  slug: citemetric-io-measure-brand-citations
  url: https://artifacts.apis.io/citemetric-io/skills/citemetric-io-measure-brand-citations.md
slug: citemetric-io
tags:
- Company
- Geo
- Generative Engine Optimization
- AI Visibility
- SEO
- Content Scoring
- MCP
- Brand Monitoring
website: https://citemetric.io/
---
