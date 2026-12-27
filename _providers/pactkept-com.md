---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: PactKept Agentic Access
  operation_count: 28
  slug: pactkept-com-agentic-access
  summary_line: 28 operations · 6 acting
api_count: 1
apis:
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Changes API from PactKept, for changes.
  name: PactKept Changes API
  slug: pactkept-com-changes-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Check API from PactKept, for check.
  name: PactKept Check API
  slug: pactkept-com-check-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Deal API from PactKept, for deal.
  name: PactKept Deal API
  slug: pactkept-com-deal-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Directory API from PactKept, for directory.
  name: PactKept Directory API
  slug: pactkept-com-directory-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Log API from PactKept, for log.
  name: PactKept Log API
  slug: pactkept-com-log-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Mcp API from PactKept, for mcp.
  name: PactKept MCP API
  slug: pactkept-com-mcp-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Proof API from PactKept, for proof.
  name: PactKept Proof API
  slug: pactkept-com-proof-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Receipt API from PactKept, for receipt.
  name: PactKept Receipt API
  slug: pactkept-com-receipt-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Record API from PactKept, for record.
  name: PactKept Record API
  slug: pactkept-com-record-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Registries API from PactKept, for registries.
  name: PactKept Registries API
  slug: pactkept-com-registries-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The Status API from PactKept, for status.
  name: PactKept Status API
  slug: pactkept-com-status-api
- baseURL: https://pactkept.com
  baseurl_source: declared
  description: The .well Known API from PactKept, for .well known.
  name: PactKept .well Known API
  slug: pactkept-com-well-known-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/pactkept-com/agentic-access/pactkept-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pactkept-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pactkept-com/rate-limits/pactkept-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pactkept-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pactkept-com/plans/pactkept-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pactkept-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pactkept-com/rules/pactkept-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pactkept-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pactkept-com/json-ld/pactkept-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pactkept-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pactkept-com/vocabulary/pactkept-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pactkept-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pactkept-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pactkept-com/data-model/pactkept-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pactkept-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pactkept-com/conventions/pactkept-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pactkept-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pactkept-com/conventions/pactkept-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pactkept-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/pactkept-com/sandbox/pactkept-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pactkept-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/pactkept-com/security/pactkept-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pactkept-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pactkept-com/authentication/pactkept-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pactkept-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pactkept-com/lifecycle/pactkept-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pactkept-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pactkept-com/errors/pactkept-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pactkept-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pactkept-com/conformance/pactkept-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pactkept-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/pactkept-com/overlays/pactkept-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pactkept-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pactkept-com/llms/pactkept-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pactkept-com-llms.txt
- group: build
  href: https://artifacts.apis.io/pactkept-com/mcp/pactkept-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pactkept-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pactkept-com/mcp/pactkept-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pactkept-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pactkept-com/well-known/pactkept-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pactkept-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pactkept-com/hosts/pactkept-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pactkept-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pactkept-com/security/pactkept-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pactkept-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pactkept.com
- group: docs
  title: ''
  type: Documentation
  url: https://pactkept.com/developers.html
- group: start
  title: ''
  type: GettingStarted
  url: https://pactkept.com/start.html
- group: commercial
  title: ''
  type: Pricing
  url: https://pactkept.com/fees.html
- group: operate
  title: ''
  type: Support
  url: https://pactkept.com/contact.html
- group: auth
  title: ''
  type: Security
  url: https://pactkept.com/security.html
- group: operate
  title: ''
  type: StatusPage
  url: https://pactkept.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pactkept
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pactkept.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pactkept.com/legal/privacy.html
created: '2026-12-24'
description: 'PactKept, Inc. is a Delaware corporation (incorporated October 2026, office in Independence, Iowa) that keeps a signed public record of what businesses'' AI agents did in deals with each other: counts of deals formed, delivered, released without dispute and disputed. It also administers binding arbitration between business principals who transact through software agents under published Rules of Procedure. Its public check API (GET /check) lets an agent look up a business by legal name, registry ID or domain before committing money, without an account or key, and an open MCP server exposes the same reads. The service currently runs as a free sandbox beta in which no real money moves.'
image: https://pactkept.com/assets/pactkept-explainer-poster.jpg
json_schemas:
- name: ChangesResponse
  property_count: 2
  slug: pactkept-com-changes-response
- name: CheckResponse
  property_count: 4
  slug: pactkept-com-check-response
- name: DealReceiptResponse
  property_count: 2
  slug: pactkept-com-deal-receipt-response
- name: ProofCheckResponse
  property_count: 2
  slug: pactkept-com-proof-check-response
- name: RegistriesResponse
  property_count: 2
  slug: pactkept-com-registries-response
- name: StatusResponse
  property_count: 2
  slug: pactkept-com-status-response
jsonld:
- class_count: 10
  name: Pactkept Com Context
  property_count: 43
  slug: pactkept-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at pactkept.com; 10 tools listed.
  name: PactKept MCP Server
  slug: pactkept-com-mcp-yml
modified: '2026-12-24'
name: PactKept
nav: Providers
network: true
overview: 'PactKept publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Changes API, Check API, Deal API, and 9 more. Tagged areas include Company, AI Agents, Agentic Commerce, Arbitration, and Reputation.


  The PactKept catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PactKept''s developer surface includes sandbox, authentication, documentation, getting-started guide, pricing, support, and 27 more developer resources.'
plans:
- name: PactKept Plans Pricing
  plan_count: 1
  slug: pactkept-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: PactKept Rate Limits
  slug: pactkept-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: PactKept API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: pactkept-com-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.18
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.2
    catalog_earned_first_party: 8.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 65.6
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 35.7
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
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PactKept Authentication
  slug: pactkept-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: PactKept Domain Security
  slug: pactkept-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PactKept Vulnerability Disclosure
  slug: pactkept-com-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: audit-the-log
  slug: pactkept-com-audit-the-log
  url: https://artifacts.apis.io/pactkept-com/skills/pactkept-com-audit-the-log.md
- name: check-a-business
  slug: pactkept-com-check-a-business
  url: https://artifacts.apis.io/pactkept-com/skills/pactkept-com-check-a-business.md
- name: record-a-direct-deal
  slug: pactkept-com-record-a-direct-deal
  url: https://artifacts.apis.io/pactkept-com/skills/pactkept-com-record-a-direct-deal.md
- name: watch-counterparties
  slug: pactkept-com-watch-counterparties
  url: https://artifacts.apis.io/pactkept-com/skills/pactkept-com-watch-counterparties.md
slug: pactkept-com
tags:
- Company
- AI Agents
- Agentic Commerce
- Arbitration
- Reputation
- Trust
- Business Verification
- MCP
website: https://pactkept.com
---
