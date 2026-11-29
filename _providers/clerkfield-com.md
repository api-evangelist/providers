---
access_model:
  confidence: medium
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
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Clerkfield Agentic Access
  operation_count: 7
  slug: clerkfield-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://clerkfield.com
  baseurl_source: declared
  description: The Account API from Clerkfield — 1 operation(s) for account.
  name: Clerkfield Account API
  slug: clerkfield-com-account-api
- baseURL: https://clerkfield.com
  baseurl_source: declared
  description: The Business verification API from Clerkfield — 2 operation(s) for business verification.
  name: Clerkfield Business verification API
  slug: clerkfield-com-business-verification-api
- baseURL: https://clerkfield.com
  baseurl_source: declared
  description: The Coverage API from Clerkfield — 1 operation(s) for coverage.
  name: Clerkfield Coverage API
  slug: clerkfield-com-coverage-api
- baseURL: https://clerkfield.com
  baseurl_source: declared
  description: The UCC liens API from Clerkfield — 3 operation(s) for ucc liens.
  name: Clerkfield UCC liens API
  slug: clerkfield-com-ucc-liens-api
artifact_total: 18
common:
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
- group: docs
  title: ''
  type: Documentation
  url: https://clerkfield.com/openapi.json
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
  type: APIReference
  url: https://clerkfield.com/openapi.json
created: '2026-11-21'
description: Clerkfield provides business verification and UCC lien search APIs for MCA funders, allowing underwriting systems to confirm a business is registered and active across 49 U.S. states and D.C., and to search UCC filings in 32 states. The platform offers sandbox mode, detailed source and date information for each record, and pricing plans for volume usage. It serves merchants and funders needing reliable official state records via a RESTful API.
image: https://clerkfield.com/assets/og-image.png
json_schemas:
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
- description: ''
  name: Clerkfield MCP Server
  slug: clerkfield-com-mcp-yml
modified: '2026-11-21'
name: Clerkfield
nav: Providers
network: true
overview: 'Clerkfield publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Business verification API, Coverage API, and 1 more. Tagged areas include Business Verification, UCC lien search, MCA funding, Compliance, and Underwriting.


  The Clerkfield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clerkfield''s developer surface includes authentication, documentation, pricing, support, engineering blog, API reference, and 19 more developer resources.'
plans:
- name: Clerkfield Plans Pricing
  plan_count: 1
  slug: clerkfield-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Clerkfield API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 1
  slug: clerkfield-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 16.6
      score: 26.3
      weight: 0.15
    base: 47.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 45.2
    discoverability: 71.7
    operational_transparency: 9.5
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
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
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
slug: clerkfield-com
tags:
- Business Verification
- UCC lien search
- MCA funding
- Compliance
- Underwriting
- State Records
website: https://clerkfield.com
---
