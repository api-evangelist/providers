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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    operation_distinctiveness: na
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
  score: 29.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://firsay.io
  baseurl_source: declared
  description: 'Firsay search API: POST /api/run takes a plain-language request (taskText) and returns people with role, project, evidence, public contacts and a match score. Bearer fsy_ key; searches use plan limits'
  name: Firsay API
  slug: firsay-io-api
- description: Remote MCP server (Streamable HTTP) exposing firsay_search, firsay_search_more, firsay_search_result, firsay_get_person and firsay_export; connect by URL with an fsy_ API key. A local stdio mode is av
  name: Firsay MCP Server
  slug: firsay-io-mcp
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/firsay-io/rate-limits/firsay-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firsay-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/firsay-io/plans/firsay-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firsay-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firsay-io/rules/firsay-io-rules.yml
  title: ''
  type: Spectral
  url: rules/firsay-io-rules.yml
- group: design
  href: https://artifacts.apis.io/firsay-io/json-ld/firsay-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firsay-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/firsay-io/vocabulary/firsay-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firsay-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/firsay-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firsay-io/data-model/firsay-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firsay-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/firsay-io/cli/firsay-io-cli.yml
  title: ''
  type: CLI
  url: cli/firsay-io-cli.yml
- group: design
  href: https://artifacts.apis.io/firsay-io/conventions/firsay-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/firsay-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/firsay-io/security/firsay-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/firsay-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/firsay-io/authentication/firsay-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firsay-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/firsay-io/errors/firsay-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firsay-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firsay-io/conformance/firsay-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firsay-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/firsay-io/overlays/firsay-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/firsay-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/firsay-io/llms/firsay-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firsay-io-llms.txt
- group: build
  href: https://artifacts.apis.io/firsay-io/mcp/firsay-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/firsay-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/firsay-io/mcp/firsay-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/firsay-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/firsay-io/well-known/firsay-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/firsay-io-security.txt
- group: agent
  href: https://artifacts.apis.io/firsay-io/well-known/firsay-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firsay-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/firsay-io/hosts/firsay-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/firsay-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/firsay-io/integrations/firsay-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/firsay-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/firsay-io/vendors/firsay-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/firsay-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/firsay-io/packages/firsay-io-packages.yml
  title: ''
  type: SDKs
  url: packages/firsay-io-packages.yml
- group: build
  href: https://artifacts.apis.io/firsay-io/packages/firsay-io-packages.yml
  title: ''
  type: Packages
  url: packages/firsay-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/firsay-io/security/firsay-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/firsay-io-vulnerability-disclosure.yml
- group: docs
  title: ''
  type: APIReference
  url: https://firsay.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://firsay.io/guides
- group: auth
  href: https://artifacts.apis.io/firsay-io/security/firsay-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firsay-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firsay.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://firsay.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://firsay.io/signup
- group: start
  title: ''
  type: Login
  url: https://firsay.io/login
- group: operate
  title: ''
  type: Support
  url: https://firsay.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firsay.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firsay.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://firsay.substack.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://firsay.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://firsay.io/privacy
created: '2026-12-25'
description: 'Firsay is a Web3 people search engine: describe who you need in one sentence and it finds founders, BD and listing managers, partnership leads, KOLs, market makers, VCs and Telegram channels across public X profiles, public crypto Telegram chats and channels, GitHub and the web, returning each person with proof from their own profile and a public contact when one exists. Developers and AI agents reach it through a bearer-key search API (POST https://firsay.io/api/run), a single-file Node CLI, an Apify Store actor, a Google Sheets formula and a remote MCP server at https://firsay.io/api/mcp. Founded in October 2026.'
image: https://firsay.io/og-image.png?v=2
json_schemas:
- name: PostApiRunRequest
  property_count: 2
  slug: firsay-io-post-api-run-request
- name: PostApiRunResponse
  property_count: 4
  slug: firsay-io-post-api-run-response
jsonld:
- class_count: 2
  name: Firsay Io Context
  property_count: 6
  slug: firsay-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at firsay.io over streamable HTTP requiring an API key; 5 tools listed.
  name: Firsay MCP Server
  slug: firsay
modified: '2026-12-25'
name: Firsay
nav: Providers
network: true
overview: 'Firsay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Cryptocurrency, People Search, and Lead Generation.


  The Firsay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Firsay''s developer surface includes CLI, authentication, API reference, documentation, pricing, signup flow, support, and 31 more developer resources.'
plans:
- name: Firsay Plans Pricing
  plan_count: 8
  slug: firsay-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Firsay Rate Limits
  slug: firsay-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Firsay API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: firsay-io-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 43.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 28.6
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
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Firsay Authentication
  slug: firsay-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Firsay Domain Security
  slug: firsay-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Firsay Vulnerability Disclosure
  slug: firsay-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: find-web3-people
  slug: firsay-io-find-web3-people
  url: https://artifacts.apis.io/firsay-io/skills/firsay-io-find-web3-people.md
slug: firsay-io
tags:
- Company
- Web3
- Cryptocurrency
- People Search
- Lead Generation
- Telegram
- MCP
- AI Agents
website: https://firsay.io/
---
