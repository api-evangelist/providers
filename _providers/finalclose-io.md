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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Final Close Agentic Access
  operation_count: 4
  slug: finalclose-io-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server that lets an AI agent search LPs, people, commitments and funds, read LP and fund profiles, find warm introduction paths, and manage the team fundraising pipeline and
  name: Final Close MCP Server
  slug: final-close-mcp-server
- baseURL: https://www.finalclose.io/api/v1
  baseurl_source: declared
  description: The Funds API from Final Close, for funds.
  name: Final Close Funds API
  slug: finalclose-io-funds-api
- baseURL: https://www.finalclose.io/api/v1
  baseurl_source: declared
  description: The Lps API from Final Close, for lps.
  name: Final Close Lps API
  slug: finalclose-io-lps-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/finalclose-io/overlays/finalclose-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finalclose-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/finalclose-io/integrations/finalclose-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/finalclose-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/finalclose-io/agentic-access/finalclose-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finalclose-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/finalclose-io/rate-limits/finalclose-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finalclose-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finalclose-io/plans/finalclose-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finalclose-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finalclose-io/rules/finalclose-io-rules.yml
  title: ''
  type: Spectral
  url: rules/finalclose-io-rules.yml
- group: design
  href: https://artifacts.apis.io/finalclose-io/json-ld/finalclose-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finalclose-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/finalclose-io/vocabulary/finalclose-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finalclose-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finalclose-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finalclose-io/data-model/finalclose-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finalclose-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/finalclose-io/conventions/finalclose-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finalclose-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finalclose-io/scopes/finalclose-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/finalclose-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/finalclose-io/lifecycle/finalclose-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/finalclose-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/finalclose-io/lifecycle/finalclose-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finalclose-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/finalclose-io/errors/finalclose-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/finalclose-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/finalclose-io/errors/finalclose-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finalclose-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finalclose-io/conformance/finalclose-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finalclose-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finalclose-io/llms/finalclose-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finalclose-io-llms.txt
- group: build
  href: https://artifacts.apis.io/finalclose-io/mcp/finalclose-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/finalclose-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/finalclose-io/mcp/finalclose-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finalclose-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finalclose-io/well-known/finalclose-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finalclose-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/finalclose-io/hosts/finalclose-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finalclose-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/finalclose-io/vendors/finalclose-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finalclose-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/finalclose-io/authentication/finalclose-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finalclose-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/finalclose-io/security/finalclose-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finalclose-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finalclose.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.finalclose.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.finalclose.io/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.finalclose.io/#pricing
- group: start
  title: ''
  type: Login
  url: https://www.finalclose.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finalclose.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finalclose.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.finalclose.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.finalclose.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.finalclose.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.finalclose.io/privacy-policy
created: '2026-12-25'
description: Final Close is a database of active limited partners (LPs) for venture, growth and private equity fund managers, built by Data Driven VC GmbH (Grünwald, Germany). GPs search LPs such as family offices, funds of funds, endowments and pensions, score them for fit against the fund they are raising, read commitments and key people, find warm introductions through their team, and run a fundraising pipeline. It publishes a remote MCP server (OAuth 2.1) and a read-only REST API for LP and fund profiles.
image: https://www.finalclose.io/final-close-mark.svg
json_schemas:
- name: Fund
  property_count: 18
  slug: finalclose-io-fund
- name: LpMatch
  property_count: 5
  slug: finalclose-io-lp-match
- name: Lp
  property_count: 19
  slug: finalclose-io-lp
jsonld:
- class_count: 4
  name: Finalclose Io Context
  property_count: 32
  slug: finalclose-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.finalclose.io over streamable HTTP requiring OAuth; 21 tools listed.
  name: Final Close MCP server
  slug: io-finalclose-final-close
modified: '2026-12-25'
name: Final Close
nav: Providers
network: true
overview: 'Final Close publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Funds API, Lps API, and 1 more. Tagged areas include Company, Venture Capital, Limited Partners, Fundraising, and Private Equity.


  The Final Close catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Final Close''s developer surface includes authentication, documentation, API reference, pricing, support, and 31 more developer resources.'
plans:
- name: Final Close Plans Pricing
  plan_count: 4
  slug: finalclose-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 6
  name: Final Close Rate Limits
  slug: finalclose-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Final Close API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: finalclose-io-rules
scopes:
- name: Final Close Scopes
  scope_count: 6
  slug: finalclose-io-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 56.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Final Close Authentication
  slug: finalclose-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Final Close Domain Security
  slug: finalclose-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: final-close
  slug: finalclose-io-final-close
  url: https://artifacts.apis.io/finalclose-io/skills/finalclose-io-final-close.md
- name: find-lps-for-a-fund
  slug: finalclose-io-find-lps-for-a-fund
  url: https://artifacts.apis.io/finalclose-io/skills/finalclose-io-find-lps-for-a-fund.md
- name: track-closed-funds
  slug: finalclose-io-track-closed-funds
  url: https://artifacts.apis.io/finalclose-io/skills/finalclose-io-track-closed-funds.md
slug: finalclose-io
tags:
- Company
- Venture Capital
- Limited Partners
- Fundraising
- Private Equity
- Investor Data
- MCP
website: https://www.finalclose.io/
---
