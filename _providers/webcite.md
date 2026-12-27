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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Webcite Agentic Access
  operation_count: 27
  slug: webcite-agentic-access
  summary_line: 27 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.webcite.co
  baseurl_source: declared
  description: Check that quotes appear in the sources you give, and open a citation at its quoted passage.
  name: Webcite Check quotes API
  slug: webcite-check-quotes-api
- baseURL: https://api.webcite.co
  baseurl_source: declared
  description: Extract financial figures with units, periods and locations, recompute totals and flag figures that conflict.
  name: Webcite Figures and conflicts API
  slug: webcite-figures-and-conflicts-api
- baseURL: https://api.webcite.co
  baseurl_source: declared
  description: Convert PDFs, scans, images, spreadsheets and office files to Markdown with page and sheet locations, split them into anchored chunks, classify them and ask numeric questions of them.
  name: Webcite Parse documents API
  slug: webcite-parse-documents-api
- baseURL: https://api.webcite.co
  baseurl_source: declared
  description: Register, publish and read immutable source representations and units, and check arithmetic against them.
  name: Webcite Retained sources API
  slug: webcite-retained-sources-api
- baseURL: https://api.webcite.co
  baseurl_source: declared
  description: Read your past verification results.
  name: Webcite Saved citations API
  slug: webcite-saved-citations-api
- baseURL: https://api.webcite.co
  baseurl_source: declared
  description: Find sources for a query, without a stance or verdict.
  name: Webcite Search sources API
  slug: webcite-search-sources-api
- baseURL: https://api.webcite.co
  baseurl_source: declared
  description: Store a file once and get an asset_id for extraction, figures or review.
  name: Webcite Upload API
  slug: webcite-upload-api
- baseURL: https://api.webcite.co
  baseurl_source: declared
  description: Check one factual claim against web sources and get citations, a stance for each source and a verdict.
  name: Webcite Verify claims API
  slug: webcite-verify-claims-api
artifact_total: 28
asyncapis:
- description: ''
  name: Webcite Webhooks
  slug: webcite-webhooks
common:
- group: other
  href: https://artifacts.apis.io/webcite/capabilities/webcite-capability-edges.yml
  title: Webcite Business Capability Map
  type: CapabilityMap
  url: capabilities/webcite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/webcite/agentic-access/webcite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/webcite-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/webcite/rate-limits/webcite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webcite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/webcite/plans/webcite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webcite-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/webcite/rules/webcite-rules.yml
  title: ''
  type: Spectral
  url: rules/webcite-rules.yml
- group: design
  href: https://artifacts.apis.io/webcite/json-ld/webcite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webcite-context.jsonld
- group: design
  href: https://artifacts.apis.io/webcite/vocabulary/webcite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webcite-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/webcite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/webcite/asyncapi/webcite-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webcite-webhooks.yml
- group: design
  href: https://artifacts.apis.io/webcite/data-model/webcite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webcite-data-model.yml
- group: build
  href: https://artifacts.apis.io/webcite/cli/webcite-cli.yml
  title: ''
  type: CLI
  url: cli/webcite-cli.yml
- group: design
  href: https://artifacts.apis.io/webcite/conventions/webcite-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/webcite-conventions.yml
- group: design
  href: https://artifacts.apis.io/webcite/conventions/webcite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webcite-conventions.yml
- group: auth
  href: https://artifacts.apis.io/webcite/authentication/webcite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webcite-authentication.yml
- group: design
  href: https://artifacts.apis.io/webcite/errors/webcite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/webcite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/webcite/conformance/webcite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webcite-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webcite/llms/webcite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webcite-llms.txt
- group: auth
  href: https://artifacts.apis.io/webcite/well-known/webcite-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webcite-security.txt
- group: auth
  href: https://artifacts.apis.io/webcite/well-known/webcite-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/webcite-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/webcite/well-known/webcite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webcite-well-known.yml
- group: other
  href: https://artifacts.apis.io/webcite/hosts/webcite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webcite-hosts.yml
- group: build
  href: https://artifacts.apis.io/webcite/packages/webcite-packages.yml
  title: ''
  type: SDKs
  url: packages/webcite-packages.yml
- group: build
  href: https://artifacts.apis.io/webcite/packages/webcite-packages.yml
  title: ''
  type: Packages
  url: packages/webcite-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://webcite.co/security
- group: start
  title: ''
  type: Sandbox
  url: https://webcite.co/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.webcite.co`
- group: auth
  href: https://artifacts.apis.io/webcite/scopes/webcite-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/webcite-scopes.yml
- group: auth
  href: https://artifacts.apis.io/webcite/security/webcite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/webcite-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/webcite/security/webcite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webcite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webcite.co
- group: docs
  title: ''
  type: Documentation
  url: https://webcite.co/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://webcite.co/api-docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://webcite.co/support
- group: company
  title: ''
  type: Blog
  url: https://webcite.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://webcite.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webcite.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webcite.co/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://webcite.co/signup
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://webcite.co/openapi.json
  - status: null
    url: https://dev.webcite.co/openapi.json
  - status: 401
    url: https://api.webcite.co/mcp
  - status: 200
    url: https://webcite.co
  reason: partner-login
  state: gated
created: '2026-11-25'
description: Webcite provides an evidence layer for AI applications and agents, offering claim verification, document parsing, OCR, and citation generation through a unified API and MCP server. It reads documents, checks every claim against sources, and returns exact evidence citations, enabling developers to add trustworthy fact‑checking to AI chatbots, search tools, and data pipelines without requiring an account or credits.
image: https://webcite.co/images/og-default.png
json_schemas:
- name: ClassifyResponseDto
  property_count: 9
  slug: webcite-classify-response-dto
- name: ExtractFiguresResponseDto
  property_count: 4
  slug: webcite-extract-figures-response-dto
- name: ExtractPagesResponseDto
  property_count: 5
  slug: webcite-extract-pages-response-dto
- name: ExtractResponseDto
  property_count: 13
  slug: webcite-extract-response-dto
- name: SearchResponseDto
  property_count: 17
  slug: webcite-search-response-dto
- name: VerifyClaimDto
  property_count: 10
  slug: webcite-verify-claim-dto
jsonld:
- class_count: 62
  name: Webcite Context
  property_count: 261
  slug: webcite-context
layout: provider
modified: '2026-11-25'
name: Webcite
nav: Providers
network: true
overview: 'Webcite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Check quotes API, Figures and conflicts API, Parse documents API, and 5 more. Tagged areas include Artificial Intelligence, Fact Checking, Document Parsing, and Evidence.


  The Webcite catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Webcite''s developer surface includes CLI, authentication, sandbox, documentation, getting-started guide, support, engineering blog, and 31 more developer resources.'
plans:
- name: Webcite Plans Pricing
  plan_count: 3
  slug: webcite-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 7
  name: Webcite Rate Limits
  slug: webcite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Webcite API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 4
  slug: webcite-rules
scopes:
- name: Webcite Scopes
  scope_count: 1
  slug: webcite-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.54
  coverage:
    artifact_dirs: 29
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Webcite Authentication
  slug: webcite-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Webcite Domain Security
  slug: webcite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Webcite Vulnerability Disclosure
  slug: webcite-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: webcite-analyze-conflicts
  slug: webcite-analyze-conflicts
  url: https://artifacts.apis.io/webcite/skills/webcite-analyze-conflicts.md
- name: webcite-check-quotes
  slug: webcite-check-quotes
  url: https://artifacts.apis.io/webcite/skills/webcite-check-quotes.md
- name: webcite-retain-source-workflow
  slug: webcite-retain-source-workflow
  url: https://artifacts.apis.io/webcite/skills/webcite-retain-source-workflow.md
- name: webcite-verify-claim
  slug: webcite-verify-claim
  url: https://artifacts.apis.io/webcite/skills/webcite-verify-claim.md
slug: webcite
tags:
- Artificial Intelligence
- Fact Checking
- Document Parsing
- Evidence
website: https://webcite.co
---
