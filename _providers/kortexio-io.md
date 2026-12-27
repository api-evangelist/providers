---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: Kortexio Agentic Access
  operation_count: 41
  slug: kortexio-io-agentic-access
  summary_line: 41 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The API keys API from Kortexio — 3 operation(s) for api keys.
  name: Kortexio API keys API
  slug: kortexio-io-api-keys-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The Apps API from Kortexio — 3 operation(s) for apps.
  name: Kortexio Apps API
  slug: kortexio-io-apps-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The Billing API from Kortexio — 6 operation(s) for billing.
  name: Kortexio Billing API
  slug: kortexio-io-billing-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The BYOK API from Kortexio — 2 operation(s) for byok.
  name: Kortexio BYOK API
  slug: kortexio-io-byok-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The MCP API from Kortexio — 3 operation(s) for mcp.
  name: Kortexio MCP API
  slug: kortexio-io-mcp-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The Memory API from Kortexio — 6 operation(s) for memory.
  name: Kortexio Memory API
  slug: kortexio-io-memory-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The Meta API from Kortexio — 2 operation(s) for meta.
  name: Kortexio Meta API
  slug: kortexio-io-meta-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The OpenAI API from Kortexio — 4 operation(s) for openai.
  name: Kortexio Open AI API
  slug: kortexio-io-openai-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The Tenants API from Kortexio — 5 operation(s) for tenants.
  name: Kortexio Tenants API
  slug: kortexio-io-tenants-api
- baseURL: https://api.kortexio.io
  baseurl_source: declared
  description: The Chat Completions API from Kortexio — 1 operation(s) for chat completions.
  name: Kortexio Chat Completions API
  slug: kortexio-io-chat-completions-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/kortexio-io/capabilities/kortexio-io-capability-edges.yml
  title: Kortexio Business Capability Map
  type: CapabilityMap
  url: capabilities/kortexio-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kortexio-io/agentic-access/kortexio-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kortexio-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kortexio-io/plans/kortexio-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kortexio-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kortexio-io/rules/kortexio-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kortexio-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kortexio-io/json-ld/kortexio-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kortexio-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kortexio-io/vocabulary/kortexio-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kortexio-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kortexio-io/data-model/kortexio-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kortexio-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/kortexio-io/conformance/kortexio-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kortexio-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kortexio-io/well-known/kortexio-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kortexio-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kortexio-io/hosts/kortexio-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kortexio-io-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kortexio
- group: auth
  href: https://artifacts.apis.io/kortexio-io/authentication/kortexio-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kortexio-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kortexio-io/security/kortexio-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kortexio-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kortexio.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.kortexio.io
- group: docs
  title: ''
  type: Documentation
  url: https://kortexio.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.kortexio.io/openapi/v1.json
- group: start
  title: ''
  type: GettingStarted
  url: https://kortexio.io/docs#getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://kortexio.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kortexio.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kortexio.io/privacy
- group: start
  title: ''
  type: SignUp
  url: https://kortexio.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.kortexio.io/account/login
- group: company
  title: ''
  type: Blog
  url: https://kortexio.io/blog
created: '2026-11-14'
description: Kortexio provides a memory and agentic layer for large language models, enabling persistent conversation state, tool usage, and data residency within the European Union. It offers an OpenAI‑compatible API that sits between applications and LLMs, handling session memory, vector storage, and safe autonomous actions without requiring developers to manage infrastructure. The service includes free and paid plans, comprehensive documentation, and a focus on privacy and compliance.
image: https://kortexio.io/og-image.png
json_schemas:
- name: GlobalWikiQueryRequestDto
  property_count: 5
  slug: kortexio-io-global-wiki-query-request-dto
- name: GlobalWikiUpsertRequestDto
  property_count: 6
  slug: kortexio-io-global-wiki-upsert-request-dto
- name: ReplaceMcpIntegrationsRequest
  property_count: 2
  slug: kortexio-io-replace-mcp-integrations-request
- name: TestMcpIntegrationRequest
  property_count: 10
  slug: kortexio-io-test-mcp-integration-request
- name: TestTenantAppLlmRequest
  property_count: 4
  slug: kortexio-io-test-tenant-app-llm-request
- name: UpdateTenantAppLlmRequest
  property_count: 4
  slug: kortexio-io-update-tenant-app-llm-request
jsonld:
- class_count: 18
  name: Kortexio Io Context
  property_count: 39
  slug: kortexio-io-context
layout: provider
modified: '2026-11-14'
name: Kortexio
nav: Providers
network: true
overview: 'Kortexio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including API keys API, Apps API, Billing API, and 7 more. Tagged areas include Artificial Intelligence, Memory, AI Agents, LLM, and Europe.


  The Kortexio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kortexio''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, and 17 more developer resources.'
plans:
- name: Kortexio Plans Pricing
  plan_count: 4
  slug: kortexio-io-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Kortexio API Rules
  rule_count: 43
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 9
  slug: kortexio-io-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 58.5
    developer_ergonomics: 51.2
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/kortexio-io/kortexio-io-2026-12-08T223358.png
security:
- kind: authentication
  name: Kortexio Authentication
  slug: kortexio-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kortexio Domain Security
  slug: kortexio-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kortexio-io
tags:
- Artificial Intelligence
- Memory
- AI Agents
- LLM
- Europe
website: https://kortexio.io/
---
