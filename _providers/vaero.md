---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Vaero Agentic Access
  operation_count: 9
  slug: vaero-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- baseURL: https://vaeroapi.com/v1
  baseurl_source: declared
  description: The Files API from Vaero, for files.
  name: Vaero Files API
  slug: vaero-files-api
- baseURL: https://vaeroapi.com/v1
  baseurl_source: declared
  description: The Fine Tuning API from Vaero, for fine tuning.
  name: Vaero Fine Tuning API
  slug: vaero-fine-tuning-api
- baseURL: https://vaeroapi.com/v1
  baseurl_source: declared
  description: The Styling API from Vaero, for styling.
  name: Vaero Styling API
  slug: vaero-styling-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/vaero/agentic-access/vaero-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaero-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vaero/rules/vaero-rules.yml
  title: ''
  type: Spectral
  url: rules/vaero-rules.yml
- group: design
  href: https://artifacts.apis.io/vaero/vocabulary/vaero-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vaero-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/vaero/changelog/vaero-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vaero-changelog.yml
- group: design
  href: https://artifacts.apis.io/vaero/conventions/vaero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vaero-conventions.yml
- group: design
  href: https://artifacts.apis.io/vaero/lifecycle/vaero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vaero-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vaero/errors/vaero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaero/conformance/vaero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaero-conformance.yml
- group: other
  href: https://artifacts.apis.io/vaero/overlays/vaero-operationids-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaero-operationids-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vaero/llms/vaero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaero-llms.txt
- group: other
  href: https://artifacts.apis.io/vaero/a2a/vaero-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vaero-a2a.yml
- group: build
  href: https://artifacts.apis.io/vaero/mcp/vaero-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vaero-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vaero/mcp/vaero-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vaero-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vaero/well-known/vaero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vaero-well-known.yml
- group: other
  href: https://artifacts.apis.io/vaero/hosts/vaero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vaero-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaero/vendors/vaero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vaero-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vaero/authentication/vaero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vaero-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vaero/security/vaero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vaero.co/
- group: company
  title: ''
  type: Blog
  url: https://www.vaero.co/blog
- group: operate
  title: ''
  type: Support
  url: https://www.vaero.co/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vaero.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vaero.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vaerohq
created: '2026-12-24'
description: 'Vaero (Vaero, Inc., San Francisco; Y Combinator-backed, founded 2023) builds AI for human writing: a content-marketing platform that custom-trains a dedicated model on a brand''s voice and writing style, then generates articles grounded in AI web search using models from OpenAI, Anthropic and Gemini, with brand-voice quality scoring and analytics on every piece of content. Its homepage advertises "API for deeper integration" (API key, RESTful JSON), documented at docs.vaero.co as the Vaero AI Style API (base https://vaeroapi.com/v1) with a published OpenAPI 3.0 contract.'
image: https://cdn.prod.website-files.com/685b819eff9131beb8ec9483/6874c9aa00f201a6ebaed4af_OG%20image.png
layout: provider
mcp_servers:
- description: 'Vaero''s docs host (docs.vaero.co, built on Mintlify) advertises a public remote MCP server in /.well-known/mcp.json (transport http, authentication none). It is a DOCUMENTATION server: its own initial'
  name: Vaero AI Style API MCP server
  slug: vaero-ai-style-api-mcp-server
modified: '2026-12-24'
name: Vaero
nav: Providers
network: true
overview: 'Vaero publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Files API, Fine Tuning API, and Styling API. Tagged areas include Company, Artificial Intelligence, Content Marketing, Generative AI, and Brand Voice.


  The Vaero catalog on APIs.io includes 1 Spectral governance ruleset.


  Vaero''s developer surface includes changelog, authentication, engineering blog, support, and 20 more developer resources.'
plans:
- name: Vaero Plans Pricing
  plan_count: 0
  slug: vaero-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Vaero Rate Limits
  slug: vaero-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Vaero API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: vaero-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vaero Authentication
  slug: vaero-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vaero Domain Security
  slug: vaero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vaero
tags:
- Company
- Artificial Intelligence
- Content Marketing
- Generative AI
- Brand Voice
- Writing
- Y Combinator
website: https://www.vaero.co/
---
