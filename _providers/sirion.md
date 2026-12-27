---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Sirion Agentic Access
  operation_count: 15
  slug: sirion-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://{tenant}.sirioncloud.com
  baseurl_source: declared
  description: Contract Requests (CDRs) that drive intake and authoring (MODELED).
  name: Sirion Contract Requests API
  slug: sirion-contract-requests-api
- baseURL: https://{tenant}.sirioncloud.com
  baseurl_source: declared
  description: Executed contracts / agreements in the SirionOne repository (MODELED).
  name: Sirion Contracts API
  slug: sirion-contracts-api
- baseURL: https://{tenant}.sirioncloud.com
  baseurl_source: declared
  description: Contract metadata fields and AI-extracted clauses (MODELED).
  name: Sirion Metadata & Clauses API
  slug: sirion-metadata-clauses-api
- baseURL: https://{tenant}.sirioncloud.com
  baseurl_source: declared
  description: Contractual obligations and performance tracking (MODELED).
  name: Sirion Obligations API
  slug: sirion-obligations-api
- baseURL: https://{tenant}.sirioncloud.com
  baseurl_source: declared
  description: Suppliers and counterparties linked to contracts (MODELED).
  name: Sirion Suppliers API
  slug: sirion-suppliers-api
- baseURL: https://{tenant}.sirioncloud.com
  baseurl_source: declared
  description: Outbound webhook subscriptions for event notifications (MODELED).
  name: Sirion Webhooks API
  slug: sirion-webhooks-api
artifact_total: 32
collections:
- collection_type: open
  name: Sirion CLM API (Modeled) Contract Requests API
  slug: open-sirion-contract-requests-api
- collection_type: open
  name: Sirion CLM API (Modeled) Contract Requests Contracts API
  slug: open-sirion-contracts-api
- collection_type: open
  name: Sirion CLM API (Modeled) Contract Requests Metadata & Clauses API
  slug: open-sirion-metadata-clauses-api
- collection_type: open
  name: Sirion CLM API (Modeled) Contract Requests Obligations API
  slug: open-sirion-obligations-api
- collection_type: open
  name: Sirion CLM API (Modeled) Contract Requests Suppliers API
  slug: open-sirion-suppliers-api
- collection_type: open
  name: Sirion CLM API (Modeled) Contract Requests Webhooks API
  slug: open-sirion-webhooks-api
- collection_type: open
  name: Sirion CLM API (Modeled)
  slug: open-sirion
common:
- group: design
  href: https://artifacts.apis.io/sirion/rules/sirion-rules.yml
  title: ''
  type: Spectral
  url: rules/sirion-rules.yml
- group: design
  href: https://artifacts.apis.io/sirion/json-ld/sirion-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sirion-context.jsonld
- group: design
  href: https://artifacts.apis.io/sirion/vocabulary/sirion-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sirion-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sirion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sirion/data-model/sirion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sirion-data-model.yml
- group: design
  href: https://artifacts.apis.io/sirion/errors/sirion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sirion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sirion/conformance/sirion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sirion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sirion/llms/sirion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sirion-llms.txt
- group: other
  href: https://artifacts.apis.io/sirion/hosts/sirion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sirion-hosts.yml
- group: build
  href: https://artifacts.apis.io/sirion/integrations/sirion-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sirion-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sirion/vendors/sirion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sirion-vendors.yml
- group: other
  href: https://artifacts.apis.io/sirion/capabilities/sirion-capability-edges.yml
  title: Sirion Business Capability Map
  type: CapabilityMap
  url: capabilities/sirion-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sirion/agentic-access/sirion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sirion-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sirion/authentication/sirion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sirion-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.sirion.ai
- group: commercial
  href: https://artifacts.apis.io/sirion/plans/sirion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sirion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sirion/rate-limits/sirion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sirion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sirion/finops/sirion-finops.yml
  title: ''
  type: FinOps
  url: finops/sirion-finops.yml
- group: auth
  href: https://artifacts.apis.io/sirion/security/sirion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sirion-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sirionlabs
created: '2026-07-12'
description: Sirion (SirionLabs) is an AI-native enterprise Contract Lifecycle Management (CLM) platform. SirionOne manages the full agreement lifecycle - authoring, negotiation, e-signature, a searchable contract repository, metadata and clause extraction, obligation and performance management, and supplier / counterparty governance. The platform exposes REST "Business API & Integrations" capabilities plus pre-built connectors (Salesforce, SAP Ariba, SAP S/4HANA, DocuSign, iPaaS) and configurable webhooks, secured with OAuth 2.0 client credentials. API access is enterprise / contract-gated - credentials are provisioned per tenant and the API reference is available to authenticated Sirion users. Endpoint paths and schemas in this entry are MODELED from public product references, not copied from a public reference document.
finops:
- has_sources: true
  method: generated
  name: Sirion Finops
  primary_unit: ''
  service_category: Contract Lifecycle Management
  slug: sirion-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sirion.png
json_schemas:
- name: Clause
  property_count: 4
  slug: sirion-clause
- name: ContractInput
  property_count: 7
  slug: sirion-contract-input
- name: ContractRequestInput
  property_count: 5
  slug: sirion-contract-request-input
- name: ContractRequest
  property_count: 8
  slug: sirion-contract-request
- name: Contract
  property_count: 9
  slug: sirion-contract
- name: Metadata
  property_count: 2
  slug: sirion-metadata
- name: Obligation
  property_count: 6
  slug: sirion-obligation
- name: Supplier
  property_count: 3
  slug: sirion-supplier
- name: Webhook
  property_count: 4
  slug: sirion-webhook
jsonld:
- class_count: 8
  name: Sirion Context
  property_count: 26
  slug: sirion-context
layout: provider
modified: '2026-07-12'
name: Sirion
nav: Providers
network: true
overview: 'Sirion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contract Requests API, Contracts API, Metadata & Clauses API, and 3 more. Tagged areas include Contract Management, Contract Lifecycle Management, Contracts, Artificial Intelligence, and Enterprise.


  The Sirion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sirion''s developer surface includes authentication and 19 more developer resources.'
plans:
- name: Sirion Plans Pricing
  plan_count: 1
  slug: sirion-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Sirion Rate Limits
  slug: sirion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Sirion API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: sirion-rules
scopes:
- name: Sirion Scopes
  scope_count: 0
  slug: sirion-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 63.5
    developer_ergonomics: 23.8
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sirion/sirion-2026-09-02T155648.png
security:
- kind: authentication
  name: Sirion Authentication
  slug: sirion-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sirion Domain Security
  slug: sirion-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: sirion-webhook-management
  slug: sirion-webhook-management
  url: https://artifacts.apis.io/sirion/skills/sirion-webhook-management.md
slug: sirion
tags:
- Contract Management
- Contract Lifecycle Management
- Contracts
- Artificial Intelligence
- Enterprise
- Legal
- Agreements
- Supplier Management
- Obligations
website: https://www.sirion.ai
---
