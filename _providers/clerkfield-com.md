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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 51.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Clerkfield Agentic Access
  operation_count: 7
  slug: clerkfield-com-agentic-access
  summary_line: 7 operations
api_count: 2
apis:
- baseURL: https://clerkfield.com
  baseurl_source: declared
  description: Returns the authenticated Clerkfield account, its plan and usage.
  name: Clerkfield Account API
  slug: clerkfield-com-account-api
- baseURL: https://clerkfield.com
  baseurl_source: declared
  description: Checks a U.S. business against its Secretary of State registry by name or entity number, returning Pass, Review or Fail with reasons, plus full records, batch checks, OFAC screening, related businesse
  name: Clerkfield Business verification API
  slug: clerkfield-com-business-verification-api
- baseURL: https://clerkfield.com
  baseurl_source: declared
  description: Reports the live per-state coverage map for business checks, UCC lien search and lender search, and per-state response timings.
  name: Clerkfield Coverage API
  slug: clerkfield-com-coverage-api
- baseURL: https://clerkfield.com
  baseurl_source: declared
  description: Searches UCC lien filings by debtor business name, retrieves a single filing, and searches by secured party (lender) in the states that support it.
  name: Clerkfield UCC liens API
  slug: clerkfield-com-ucc-liens-api
artifact_total: 21
common:
- group: build
  href: https://artifacts.apis.io/clerkfield-com/mcp/clerkfield-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clerkfield-com-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/clerkfield-com/packages/clerkfield-com-packages.yml
  title: ''
  type: SDKs
  url: packages/clerkfield-com-packages.yml
- group: build
  href: https://artifacts.apis.io/clerkfield-com/packages/clerkfield-com-packages.yml
  title: ''
  type: Packages
  url: packages/clerkfield-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/clerkfield-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/clerkfield-com/integrations/clerkfield-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clerkfield-com-integration-edges.yml
- group: start
  title: ''
  type: SignUp
  url: https://clerkfield.com/registered-agent-lookup
- group: agent
  href: https://artifacts.apis.io/clerkfield-com/agentic-access/clerkfield-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clerkfield-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clerkfield-com/plans/clerkfield-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clerkfield-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clerkfield-com/rules/clerkfield-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clerkfield-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clerkfield-com/json-ld/clerkfield-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clerkfield-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clerkfield-com/vocabulary/clerkfield-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clerkfield-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clerkfield-com/data-model/clerkfield-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clerkfield-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/clerkfield-com/errors/clerkfield-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clerkfield-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clerkfield-com/conformance/clerkfield-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clerkfield-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clerkfield-com/llms/clerkfield-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clerkfield-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/clerkfield-com/mcp/clerkfield-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clerkfield-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clerkfield-com/well-known/clerkfield-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clerkfield-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clerkfield-com/hosts/clerkfield-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clerkfield-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://clerkfield.com/security
- group: auth
  href: https://artifacts.apis.io/clerkfield-com/authentication/clerkfield-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clerkfield-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clerkfield-com/security/clerkfield-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clerkfield-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clerkfield-com/security/clerkfield-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clerkfield-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clerkfield.com
- group: commercial
  title: ''
  type: Pricing
  url: https://clerkfield.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clerkfield.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clerkfield.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://clerkfield.com/contact
- group: company
  title: ''
  type: Blog
  url: https://clerkfield.com/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clerkfield.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://clerkfield.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://clerkfield.com/openapi.json
- group: other
  title: ''
  type: APIsJSON
  url: https://clerkfield.com/apis.json
created: '2026-11-21'
description: Clerkfield is a Secretary of State business search API and UCC lien search API. It checks a U.S. business against its state registry in all 50 states and D.C. (Pass, Review or Fail with the reasons), searches UCC filings by business name across the states on its live coverage map, and by lender in a subset of them. Every result names its official source and date. Access is self-serve and free during the beta, with no contract, card or minimum, through a REST API, a remote MCP server and an npm MCP package.
image: https://clerkfield.com/assets/og-image.png
json_schemas:
- name: Account
  property_count: 3
  slug: clerkfield-com-account
- name: BusinessRecord
  property_count: 23
  slug: clerkfield-com-business-record
- name: CheckResult
  property_count: 8
  slug: clerkfield-com-check-result
- name: LenderSearchResult
  property_count: 6
  slug: clerkfield-com-lender-search-result
- name: LienFiling
  property_count: 11
  slug: clerkfield-com-lien-filing
- name: LienSearchResult
  property_count: 4
  slug: clerkfield-com-lien-search-result
- name: StateCoverage
  property_count: 14
  slug: clerkfield-com-state-coverage
jsonld:
- class_count: 11
  name: Clerkfield Com Context
  property_count: 67
  slug: clerkfield-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at clerkfield.com requiring OAuth; 4 tools listed.
  name: Clerkfield MCP server
  slug: clerkfield-mcp-server
modified: '2026-12-11'
name: Clerkfield
nav: Providers
network: true
overview: 'Clerkfield publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Business verification API, Coverage API, and 1 more. Tagged areas include Business Verification, UCC lien search, MCA funding, Compliance, and Underwriting.


  The Clerkfield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clerkfield''s developer surface includes signup flow, authentication, pricing, support, engineering blog, documentation, API reference, and 25 more developer resources.'
plans:
- name: Clerkfield Plans Pricing
  plan_count: 2
  slug: clerkfield-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Clerkfield API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 2
  slug: clerkfield-com-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 16.6
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 57.4
    discoverability: 81.7
    operational_transparency: 9.5
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clerkfield Authentication
  slug: clerkfield-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Clerkfield Domain Security
  slug: clerkfield-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clerkfield Trust Center
  slug: clerkfield-com-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: clerkfield-com-business-verification
  slug: clerkfield-com-business-verification
  url: https://artifacts.apis.io/clerkfield-com/skills/clerkfield-com-business-verification.md
- name: get-business
  slug: clerkfield-com-get-business
  url: https://artifacts.apis.io/clerkfield-com/skills/clerkfield-com-get-business.md
slug: clerkfield-com
tags:
- Business Verification
- UCC lien search
- MCA funding
- Compliance
- Underwriting
- State Records
- KYB
- MCP
website: https://clerkfield.com
---
