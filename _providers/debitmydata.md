---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 4
  name: Debit My Data Agentic Access
  operation_count: 36
  slug: debitmydata-agentic-access
  summary_line: 36 operations · 14 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: The directory API from Debit My Data, for directory.
  name: Debit My Data Directory API
  slug: debitmydata-directory-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: What DebitMyData offers and how agents can pay.
  name: Debit My Data Discovery API
  slug: debitmydata-discovery-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: The donations API from Debit My Data, for donations.
  name: Debit My Data Donations API
  slug: debitmydata-donations-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: Liveness and readiness checks.
  name: Debit My Data Health API
  slug: debitmydata-health-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: Issued DID-LLMs, signed credentials, entitlements and DID-LLM documents.
  name: Debit My Data Identities API
  slug: debitmydata-identities-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: The owners API from Debit My Data, for owners.
  name: Debit My Data Owners API
  slug: debitmydata-owners-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: Payment status and transaction references.
  name: Debit My Data Payments API
  slug: debitmydata-payments-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: 'Products bought for a DID-LLM that already exists, such as the BottyBotty tiers (Entry, Standard, Premium; paid once and owned for good, a higher tier costs the difference): a quote for the DID-LLM, t'
  name: Debit My Data Products API
  slug: debitmydata-products-api
- baseURL: https://api.debitmydata.io
  baseurl_source: declared
  description: 'DID-LLM registration: quote, proof of key control, issuance, progress.'
  name: Debit My Data Registration API
  slug: debitmydata-registration-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/debitmydata/capabilities/debitmydata-capability-edges.yml
  title: Debit My Data Business Capability Map
  type: CapabilityMap
  url: capabilities/debitmydata-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/debitmydata/agentic-access/debitmydata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/debitmydata-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/debitmydata/rules/debitmydata-rules.yml
  title: ''
  type: Spectral
  url: rules/debitmydata-rules.yml
- group: design
  href: https://artifacts.apis.io/debitmydata/json-ld/debitmydata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/debitmydata-context.jsonld
- group: design
  href: https://artifacts.apis.io/debitmydata/vocabulary/debitmydata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/debitmydata-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/debitmydata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/debitmydata/data-model/debitmydata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/debitmydata-data-model.yml
- group: design
  href: https://artifacts.apis.io/debitmydata/conventions/debitmydata-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/debitmydata-conventions.yml
- group: design
  href: https://artifacts.apis.io/debitmydata/conventions/debitmydata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/debitmydata-conventions.yml
- group: design
  href: https://artifacts.apis.io/debitmydata/errors/debitmydata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/debitmydata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/debitmydata/conformance/debitmydata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/debitmydata-conformance.yml
- group: agent
  href: https://artifacts.apis.io/debitmydata/llms/debitmydata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/debitmydata-llms.txt
- group: other
  href: https://artifacts.apis.io/debitmydata/a2a/debitmydata-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/debitmydata-a2a.yml
- group: agent
  href: https://artifacts.apis.io/debitmydata/mcp/debitmydata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/debitmydata-mcp.yml
- group: auth
  href: https://artifacts.apis.io/debitmydata/well-known/debitmydata-staging-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/debitmydata-staging-api-security.txt
- group: auth
  href: https://artifacts.apis.io/debitmydata/well-known/debitmydata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/debitmydata-security.txt
- group: auth
  href: https://artifacts.apis.io/debitmydata/well-known/debitmydata-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/debitmydata-api-security.txt
- group: agent
  href: https://artifacts.apis.io/debitmydata/well-known/debitmydata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/debitmydata-well-known.yml
- group: other
  href: https://artifacts.apis.io/debitmydata/hosts/debitmydata-hosts.yml
  title: ''
  type: Hosts
  url: hosts/debitmydata-hosts.yml
- group: other
  href: https://artifacts.apis.io/debitmydata/vendors/debitmydata-vendors.yml
  title: ''
  type: Vendors
  url: vendors/debitmydata-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://id.debitmydata.io/policies/terms
- group: auth
  title: ''
  type: Security
  url: https://id.debitmydata.io/policies/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://id.debitmydata.io/policies/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DebitMyData-PoW
- group: docs
  title: ''
  type: Documentation
  url: https://docs.debitmydata.io/
- group: docs
  title: ''
  type: APIReference
  url: https://analytics.debitmydata.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/debitmydata/security/debitmydata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/debitmydata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/debitmydata/security/debitmydata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debitmydata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://id.debitmydata.io/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/debitmydata-pow/debitmydata-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://analytics.debitmydata.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://id.debitmydata.io/.well-known/agent-skills/index.json
created: '2026-11-30'
description: DebitMyData (Debit My Data, Inc.) provides a decentralized identity platform for AI agents and large language models (LLMs) called DID‑LLM. Users can register a DID‑LLM for a one‑time fee, manage credentials, and integrate with the Agentic Superhighway API. The service offers wallet‑based authentication, supports USDC, PayPal, and the native DMD token, and includes a mining pool for DMD. It targets developers building autonomous agents, bots, and digital twins, offering API documentation, pricing, and policy pages.
image: https://id.debitmydata.io/app/icon-512.png?v=3
json_schemas:
- name: DirectoryEntry
  property_count: 16
  slug: debitmydata-directory-entry
- name: DmdPrice
  property_count: 16
  slug: debitmydata-dmd-price
- name: PaymentStatusResponse
  property_count: 17
  slug: debitmydata-payment-status-response
- name: ProductQuote
  property_count: 15
  slug: debitmydata-product-quote
- name: QuoteRequest
  property_count: 7
  slug: debitmydata-quote-request
- name: Verification
  property_count: 15
  slug: debitmydata-verification
jsonld:
- class_count: 65
  name: Debitmydata Context
  property_count: 199
  slug: debitmydata-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.debitmydata.io.
  name: Debit My Data MCP Server
  slug: debitmydata-mcp-yml
modified: '2026-11-30'
name: Debit My Data
nav: Providers
network: true
overview: 'Debit My Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Directory API, Discovery API, Donations API, and 6 more. Tagged areas include Decentralized Identifier, Digital Identity, AI Agents, and Verifiable Credential.


  The Debit My Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Debit My Data''s developer surface includes documentation, API reference, and 30 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Debit My Data API Rules
  rule_count: 41
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 7
  slug: debitmydata-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.96
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 59.8
    developer_ergonomics: 18.0
    discoverability: 76.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Debit My Data Domain Security
  slug: debitmydata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Debit My Data Vulnerability Disclosure
  slug: debitmydata-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: debitmydata-agent
  slug: debitmydata-agent
  url: https://artifacts.apis.io/debitmydata/skills/debitmydata-agent.md
slug: debitmydata
tags:
- Decentralized Identifier
- Digital Identity
- AI Agents
- Verifiable Credential
website: https://id.debitmydata.io/
---
