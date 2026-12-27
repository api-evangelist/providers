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
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Antecedint Agentic Access
  operation_count: 69
  slug: antecedint-com-agentic-access
  summary_line: 69 operations · 13 acting
api_count: 1
apis:
- baseURL: https://mcp.antecedint.com/api/v1
  baseurl_source: declared
  description: 'REST and MCP access to Antecedint legal data: semantic prior-art search over US and EP patents, patent records, families and assignments, design-patent search, examiner statistics, USPTO reference mat'
  name: Antecedint API
  slug: antecedint-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/antecedint-com/agentic-access/antecedint-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/antecedint-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/antecedint-com/authentication/antecedint-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/antecedint-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/antecedint-com/rate-limits/antecedint-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/antecedint-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/antecedint-com/plans/antecedint-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/antecedint-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/antecedint-com/rules/antecedint-com-rules.yml
  title: ''
  type: Spectral
  url: rules/antecedint-com-rules.yml
- group: design
  href: https://artifacts.apis.io/antecedint-com/json-ld/antecedint-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/antecedint-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/antecedint-com/vocabulary/antecedint-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/antecedint-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/antecedint-com/data-model/antecedint-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/antecedint-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://antecedint.com/trust
- group: design
  href: https://artifacts.apis.io/antecedint-com/errors/antecedint-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/antecedint-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/antecedint-com/conformance/antecedint-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/antecedint-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/antecedint-com/llms/antecedint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/antecedint-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/antecedint-com/well-known/antecedint-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/antecedint-com-security.txt
- group: auth
  href: https://artifacts.apis.io/antecedint-com/well-known/antecedint-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/antecedint-com-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/antecedint-com/well-known/antecedint-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/antecedint-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/antecedint-com/hosts/antecedint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/antecedint-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://antecedint.com/support
- group: auth
  title: ''
  type: Security
  url: https://antecedint.com/security
- group: start
  title: ''
  type: Sandbox
  url: https://antecedint.com/sandbox
- group: start
  title: ''
  type: Login
  url: https://antecedint.com/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://antecedint.com/docs
- group: auth
  href: https://artifacts.apis.io/antecedint-com/security/antecedint-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/antecedint-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/antecedint-com/security/antecedint-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/antecedint-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/antecedint-com/security/antecedint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antecedint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antecedint.com
- group: docs
  title: ''
  type: Documentation
  url: https://antecedint.com/docs/api
- group: agent
  title: ''
  type: LLMsTxt
  url: https://antecedint.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://antecedint.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://antecedint.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://antecedint.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/antecedint
- group: operate
  title: ''
  type: StatusPage
  url: https://antecedint.com/status
- group: agent
  href: https://artifacts.apis.io/antecedint-com/mcp/antecedint-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/antecedint-com-mcp.yml
created: '2026-12-16'
description: Antecedint is a Nashville-based legal data company serving prior-art search over US and European (EP) patents, plus US and Canadian case law and US federal tax law, built from the public record. It exposes the same data through a remote MCP server (registered as com.antecedint/antecedint) and a plain REST API on mcp.antecedint.com, authenticated with an API key sent as a Bearer token; a free key is available with a verified email, and an open no-key ask endpoint serves agents with only a fetch tool.
image: https://antecedint.com/brand/antecedint-mark.svg
jsonld:
- class_count: 1
  name: Antecedint Com Context
  property_count: 5
  slug: antecedint-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.antecedint.com requiring an API key; 10 tools listed.
  name: Antecedint MCP server
  slug: antecedint-mcp-server
modified: '2026-12-16'
name: Antecedint
nav: Providers
network: true
overview: 'Antecedint publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Patents, Prior Art, Legal, and Case Law.


  The Antecedint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Antecedint''s developer surface includes authentication, support, sandbox, API reference, documentation, pricing, and 27 more developer resources.'
plans:
- name: Antecedint Plans Pricing
  plan_count: 10
  slug: antecedint-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Antecedint Rate Limits
  slug: antecedint-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Antecedint API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 10
  slug: antecedint-com-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.83
  coverage:
    artifact_dirs: 19
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Antecedint Authentication
  slug: antecedint-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Antecedint Domain Security
  slug: antecedint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Antecedint Vulnerability Disclosure
  slug: antecedint-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Antecedint Trust Center
  slug: antecedint-com-trust-center
  summary_line: SOC 2
slug: antecedint-com
tags:
- Company
- Patents
- Prior Art
- Legal
- Case Law
- Tax Law
- Intellectual Property
- MCP
- Search
website: https://antecedint.com
---
