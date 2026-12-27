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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Plancia Agentic Access
  operation_count: 7
  slug: plancia-io-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://plancia.io
  baseurl_source: declared
  description: Balance and keys of the account.
  name: Plancia Account API
  slug: plancia-io-account-api
- baseURL: https://plancia.io
  baseurl_source: declared
  description: 'Asynchronous: create the job, then poll it.'
  name: Plancia Clips API
  slug: plancia-io-clips-api
- baseURL: https://plancia.io
  baseurl_source: declared
  description: State and file of a job.
  name: Plancia Jobs API
  slug: plancia-io-jobs-api
- baseURL: https://plancia.io
  baseurl_source: declared
  description: No key needed.
  name: Plancia Public API
  slug: plancia-io-public-api
- baseURL: https://plancia.io
  baseurl_source: declared
  description: 'Asynchronous by default: the job starts at once (202) and you poll GET /v1/jobs/{id}. attendi_sincrono: true (or Prefer: wait) still returns the old blocking answer.'
  name: Plancia Translation API
  slug: plancia-io-translation-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/plancia-io/agentic-access/plancia-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plancia-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/plancia-io/rate-limits/plancia-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plancia-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plancia-io/plans/plancia-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plancia-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/rules/plancia-io-rules.yml
  title: ''
  type: Spectral
  url: rules/plancia-io-rules.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/json-ld/plancia-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plancia-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/plancia-io/vocabulary/plancia-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plancia-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plancia-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/data-model/plancia-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plancia-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/conventions/plancia-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plancia-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/conventions/plancia-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plancia-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/plancia-io/authentication/plancia-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plancia-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/plancia-io/lifecycle/plancia-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/plancia-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/lifecycle/plancia-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plancia-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/errors/plancia-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/plancia-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/errors/plancia-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plancia-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plancia-io/conformance/plancia-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plancia-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/plancia-io/overlays/plancia-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plancia-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/plancia-io/llms/plancia-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plancia-io-llms.txt
- group: build
  href: https://artifacts.apis.io/plancia-io/mcp/plancia-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/plancia-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plancia-io/mcp/plancia-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plancia-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/plancia-io/hosts/plancia-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plancia-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/plancia-io/vendors/plancia-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plancia-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/plancia-io/packages/plancia-io-packages.yml
  title: ''
  type: SDKs
  url: packages/plancia-io-packages.yml
- group: build
  href: https://artifacts.apis.io/plancia-io/packages/plancia-io-packages.yml
  title: ''
  type: Packages
  url: packages/plancia-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/plancia-io/security/plancia-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plancia-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plancia.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plancia.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://plancia.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://plancia.io/sviluppatori/api.md
- group: build
  title: ''
  type: CodeExamples
  url: https://plancia.io/developers/examples/
- group: commercial
  title: ''
  type: Pricing
  url: https://plancia.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://plancia.io/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://plancia.io/faq/
- group: company
  title: ''
  type: About
  url: https://plancia.io/about/
- group: start
  title: ''
  type: SignUp
  url: https://plancia.io/area.html#registrati
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plancia.io/legale.html#termini
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plancia.io/legale.html#privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/amatoshitube/plancia-mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://plancia.io/llms.txt
created: '2026-12-25'
description: Plancia is a pay-as-you-go AI video service operated by Altura Labs OÜ (Tallinn, Estonia) that generates social videos with narration, voiceover and captions from a short written prompt, and translates existing videos into other languages with the speaker's own voice, speech-timed dubbing or real lip sync. Credits are prepaid 1:1 in euros and never expire. A developer API (API key from the account area) exposes AI clip generation, video translation, asynchronous job polling and a public price list, and an open-source MCP server makes those tools available to Claude, Cursor, VS Code and other MCP clients.
image: https://plancia.io/static/img/logo-plancia.svg
jsonld:
- class_count: 1
  name: Plancia Io Context
  property_count: 2
  slug: plancia-io-context
layout: provider
mcp_servers:
- description: Open-source (MIT) MCP server published by Plancia (Altura Labs OÜ) and linked from plancia.io/llms.txt. It is a local stdio server (Python, FastMCP) that wraps the public Plancia REST API at https://p
  name: Plancia MCP Server
  slug: plancia-mcp-server
modified: '2026-12-25'
name: Plancia
nav: Providers
network: true
overview: 'Plancia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Clips API, Jobs API, and 2 more. Tagged areas include Company, AI Video, Video Generation, Video Translation, and Lip Sync.


  The Plancia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plancia''s developer surface includes authentication, documentation, API reference, code examples, pricing, support, FAQ, and 32 more developer resources.'
plans:
- name: Plancia Plans Pricing
  plan_count: 7
  slug: plancia-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Plancia Rate Limits
  slug: plancia-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Plancia API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 2
  slug: plancia-io-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.72
  coverage:
    artifact_dirs: 25
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 50.6
    discoverability: 71.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plancia Authentication
  slug: plancia-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Plancia Domain Security
  slug: plancia-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: plancia-create-ai-clip
  slug: plancia-io-create-ai-clip
  url: https://artifacts.apis.io/plancia-io/skills/plancia-io-create-ai-clip.md
- name: plancia-translate-video
  slug: plancia-io-translate-video
  url: https://artifacts.apis.io/plancia-io/skills/plancia-io-translate-video.md
slug: plancia-io
tags:
- Company
- AI Video
- Video Generation
- Video Translation
- Lip Sync
- Dubbing
- MCP
- Pay-as-you-go
website: https://plancia.io/
---
