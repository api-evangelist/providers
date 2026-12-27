---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 2
  name: Benchify Agentic Access
  operation_count: 87
  slug: benchify-agentic-access
  summary_line: 87 operations · 49 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://docs.benchify.com
  baseurl_source: declared
  description: Contract document management - upload, view, delete, and manage contract documents
  name: Benchify Contracts API
  slug: benchify-contracts-api
- baseURL: https://docs.benchify.com
  baseurl_source: declared
  description: The Health API from Benchify, for health.
  name: Benchify Health API
  slug: benchify-health-api
- baseURL: https://docs.benchify.com
  baseurl_source: declared
  description: Contract optimization and AI-powered redline generation
  name: Benchify Optimization API
  slug: benchify-optimization-api
- baseURL: https://docs.benchify.com
  baseurl_source: declared
  description: Track and manage proposed changes to contracts
  name: Benchify Redlines API
  slug: benchify-redlines-api
- baseURL: https://docs.benchify.com
  baseurl_source: declared
  description: Manage test datasets for contract evaluation
  name: Benchify Test Data API
  slug: benchify-test-data-api
- baseURL: https://docs.benchify.com
  baseurl_source: declared
  description: User profile management - create, read, update user accounts
  name: Benchify Users API
  slug: benchify-users-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/benchify/capabilities/benchify-capability-edges.yml
  title: Benchify Business Capability Map
  type: CapabilityMap
  url: capabilities/benchify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/benchify/agentic-access/benchify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/benchify-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/benchify/rules/benchify-rules.yml
  title: ''
  type: Spectral
  url: rules/benchify-rules.yml
- group: design
  href: https://artifacts.apis.io/benchify/json-ld/benchify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/benchify-context.jsonld
- group: design
  href: https://artifacts.apis.io/benchify/vocabulary/benchify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/benchify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/benchify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/benchify/data-model/benchify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/benchify-data-model.yml
- group: auth
  href: https://artifacts.apis.io/benchify/authentication/benchify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/benchify-authentication.yml
- group: design
  href: https://artifacts.apis.io/benchify/errors/benchify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/benchify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/benchify/conformance/benchify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/benchify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/benchify/llms/benchify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benchify-llms.txt
- group: other
  href: https://artifacts.apis.io/benchify/a2a/benchify-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/benchify-a2a.yml
- group: agent
  href: https://artifacts.apis.io/benchify/well-known/benchify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benchify-well-known.yml
- group: other
  href: https://artifacts.apis.io/benchify/hosts/benchify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benchify-hosts.yml
- group: other
  href: https://artifacts.apis.io/benchify/vendors/benchify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benchify-vendors.yml
- group: build
  href: https://artifacts.apis.io/benchify/packages/benchify-packages.yml
  title: ''
  type: SDKs
  url: packages/benchify-packages.yml
- group: build
  href: https://artifacts.apis.io/benchify/packages/benchify-packages.yml
  title: ''
  type: Packages
  url: packages/benchify-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.benchify.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benchify.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.benchify.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/benchify
- group: docs
  title: ''
  type: APIReference
  url: https://docs.benchify.com/api-reference/contracts/audit-a-contract-computation
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.benchify.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.benchify.com/
- group: auth
  href: https://artifacts.apis.io/benchify/security/benchify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benchify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.benchify.com
created: '2026-12-10'
description: Benchify provides contract execution software for benefit plans, turning complex benefit contracts into code, pricing each claim, modeling scenarios, and tracing every dollar back to its originating clause. Backed by Y Combinator, the platform serves brokers, consultants, self‑funded employers and vendors, offering tools for bids, renewals, reconciliations and vendor pitches. It aims to bring determinism and transparency to healthcare contract management, helping users understand pricing, ambiguities, and leverage in contract terms.
image: https://benchify.com/opengraph-image?fbb12cf909589673
json_schemas:
- name: AuditResponse
  property_count: 8
  slug: benchify-audit-response
- name: ContractDetailResponse
  property_count: 12
  slug: benchify-contract-detail-response
- name: ContractDocumentResponse
  property_count: 12
  slug: benchify-contract-document-response
- name: DependencyGraphResponse
  property_count: 4
  slug: benchify-dependency-graph-response
- name: RedlineResponse
  property_count: 18
  slug: benchify-redline-response
- name: UpdateSpecResponse
  property_count: 8
  slug: benchify-update-spec-response
jsonld:
- class_count: 92
  name: Benchify Context
  property_count: 165
  slug: benchify-context
layout: provider
modified: '2026-12-10'
name: Benchify
nav: Providers
network: true
overview: 'Benchify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contracts API, Health API, Optimization API, and 3 more. Tagged areas include Company, Healthcare, Benefits, Contract Management, and Software-as-a-Service.


  The Benchify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Benchify''s developer surface includes authentication, pricing, API reference, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Benchify API Rules
  rule_count: 57
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 15
  slug: benchify-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.46
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Benchify Authentication
  slug: benchify-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Benchify Domain Security
  slug: benchify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: benchify-create-and-fetch-contract
  slug: benchify-create-and-fetch-contract
  url: https://artifacts.apis.io/benchify/skills/benchify-create-and-fetch-contract.md
- name: benchify-create-and-manage-redline
  slug: benchify-create-and-manage-redline
  url: https://artifacts.apis.io/benchify/skills/benchify-create-and-manage-redline.md
- name: benchify-manage-organization-members
  slug: benchify-manage-organization-members
  url: https://artifacts.apis.io/benchify/skills/benchify-manage-organization-members.md
- name: benchify-upload-and-retrieve-test-data
  slug: benchify-upload-and-retrieve-test-data
  url: https://artifacts.apis.io/benchify/skills/benchify-upload-and-retrieve-test-data.md
slug: benchify
tags:
- Company
- Healthcare
- Benefits
- Contract Management
- Software-as-a-Service
website: https://www.benchify.com
---
