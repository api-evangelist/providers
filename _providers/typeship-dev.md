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
  - rate-limits
  - security
  trial: false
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: Typeship Agentic Access
  operation_count: 42
  slug: typeship-dev-agentic-access
  summary_line: 42 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: List and revoke keys. Creation is console-only.
  name: Typeship API Keys API
  slug: typeship-dev-api-keys-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: Where each Target's package goes, such as a GitHub repository or a hosted MCP endpoint.
  name: Typeship Deliveries API
  slug: typeship-dev-deliveries-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: One reviewed package change per Target, its files, conflict decisions, and history recovery.
  name: Typeship Drafts API
  slug: typeship-dev-drafts-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: Immutable file snapshots from Spec Revisions, Generations, and Drafts, read in bounded chunks.
  name: Typeship Files API
  slug: typeship-dev-files-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: One attempt to produce one Target from one immutable Spec Revision.
  name: Typeship Generations API
  slug: typeship-dev-generations-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: The organization behind the presented credential and its defaults.
  name: Typeship Organization API
  slug: typeship-dev-organization-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: Generate one package from an inline or URL Spec without creating a Project, and download it.
  name: Typeship Packages API
  slug: typeship-dev-packages-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: One API product, its Spec, shared generated-client defaults, and generation controls.
  name: Typeship Projects API
  slug: typeship-dev-projects-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: Immutable package versions a Target released, and their registry publishing.
  name: Typeship Releases API
  slug: typeship-dev-releases-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: Immutable resolved graphs and the exact source files Projects observed and generated from.
  name: Typeship Spec Revisions API
  slug: typeship-dev-spec-revisions-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: Authored API source, patches, GraphQL settings, Diagnostic policy, and current revision.
  name: Typeship Specs API
  slug: typeship-dev-specs-api
- baseURL: https://typeship.dev/api/v1
  baseurl_source: declared
  description: Independently configured CLI, MCP, and SDK products.
  name: Typeship Targets API
  slug: typeship-dev-targets-api
artifact_total: 27
asyncapis:
- description: ''
  name: Typeship Dev Webhooks
  slug: typeship-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/typeship-dev/capabilities/typeship-dev-capability-edges.yml
  title: Typeship Business Capability Map
  type: CapabilityMap
  url: capabilities/typeship-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/typeship-dev/agentic-access/typeship-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/typeship-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/typeship-dev/rate-limits/typeship-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/typeship-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/typeship-dev/plans/typeship-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/typeship-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/typeship-dev/rules/typeship-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/typeship-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/typeship-dev/json-ld/typeship-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/typeship-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/typeship-dev/vocabulary/typeship-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/typeship-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/typeship-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/typeship-dev/asyncapi/typeship-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/typeship-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/typeship-dev/data-model/typeship-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/typeship-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/typeship-dev/conventions/typeship-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/typeship-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/typeship-dev/conventions/typeship-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/typeship-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/typeship-dev/authentication/typeship-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/typeship-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/typeship-dev/errors/typeship-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/typeship-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/typeship-dev/conformance/typeship-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/typeship-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/typeship-dev/llms/typeship-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typeship-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/typeship-dev/well-known/typeship-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/typeship-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/typeship-dev/hosts/typeship-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/typeship-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/typeship-dev/vendors/typeship-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/typeship-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://typeship.dev/legal/terms
- group: start
  title: ''
  type: Sandbox
  url: https://typeship.dev/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://typeship.dev/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://typeship.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://typeship.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://typeship.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://typeship.dev/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://typeship.dev/docs/api/releases/getRelease
- group: auth
  href: https://artifacts.apis.io/typeship-dev/security/typeship-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typeship-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://typeship.dev/
created: '2026-11-27'
description: Typeship is the Agent Experience company that builds client‑side interfaces for APIs. By pointing Typeship at an OpenAPI or GraphQL spec it can generate a CLI, an MCP server, or native SDKs for TypeScript, Python, and Go. It keeps these interfaces up‑to‑date as the contract evolves, automatically testing changes, opening pull requests with changelogs, and ensuring compatibility. Typeship also offers an API, CLI, and MCP server for automating the generation process, with public documentation and markdown twins for all pages.
image: https://typeship.dev/opengraph-image?3febeed11e27cf97
json_schemas:
- name: CreateProjectRequest
  property_count: 5
  slug: typeship-dev-create-project-request
- name: DeliveryResponse
  property_count: 13
  slug: typeship-dev-delivery-response
- name: GenerationResult
  property_count: 7
  slug: typeship-dev-generation-result
- name: Spec
  property_count: 12
  slug: typeship-dev-spec
- name: SpecUpdateRequest
  property_count: 4
  slug: typeship-dev-spec-update-request
- name: TargetCreateRequest
  property_count: 8
  slug: typeship-dev-target-create-request
jsonld:
- class_count: 120
  name: Typeship Dev Context
  property_count: 222
  slug: typeship-dev-context
layout: provider
modified: '2026-11-27'
name: Typeship
nav: Providers
network: true
overview: 'Typeship publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Keys API, Deliveries API, Drafts API, and 9 more. Tagged areas include Agent Experience, API Generation, SDK, CLI, and MCP.


  The Typeship catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Typeship''s developer surface includes authentication, sandbox, documentation, pricing, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: Typeship Plans Pricing
  plan_count: 3
  slug: typeship-dev-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Typeship Rate Limits
  slug: typeship-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Typeship API Rules
  rule_count: 59
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 7
  slug: typeship-dev-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.24
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.0
    developer_ergonomics: 52.8
    discoverability: 83.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Typeship Authentication
  slug: typeship-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Typeship Domain Security
  slug: typeship-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-project
  slug: typeship-dev-create-project
  url: https://artifacts.apis.io/typeship-dev/skills/typeship-dev-create-project.md
slug: typeship-dev
tags:
- Agent Experience
- API Generation
- SDK
- CLI
- MCP
website: https://typeship.dev/
---
