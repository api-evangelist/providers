---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DisputeNinja Agentic Access
  operation_count: 5
  slug: disputeninja-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.disputeninja.io/api/v1
  baseurl_source: declared
  description: The Disputes API from DisputeNinja, for disputes.
  name: DisputeNinja Disputes API
  slug: disputeninja-disputes-api
- baseURL: https://app.disputeninja.io/api/v1
  baseurl_source: declared
  description: The Files API from DisputeNinja, for files.
  name: DisputeNinja Files API
  slug: disputeninja-files-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/disputeninja/agentic-access/disputeninja-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/disputeninja-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/disputeninja/rate-limits/disputeninja-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/disputeninja-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/disputeninja/rules/disputeninja-rules.yml
  title: ''
  type: Spectral
  url: rules/disputeninja-rules.yml
- group: design
  href: https://artifacts.apis.io/disputeninja/json-ld/disputeninja-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/disputeninja-context.jsonld
- group: design
  href: https://artifacts.apis.io/disputeninja/vocabulary/disputeninja-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/disputeninja-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/disputeninja/data-model/disputeninja-data-model.yml
  title: ''
  type: DataModel
  url: data-model/disputeninja-data-model.yml
- group: design
  href: https://artifacts.apis.io/disputeninja/conventions/disputeninja-conventions.yml
  title: ''
  type: Conventions
  url: conventions/disputeninja-conventions.yml
- group: operate
  href: https://artifacts.apis.io/disputeninja/lifecycle/disputeninja-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/disputeninja-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/disputeninja/lifecycle/disputeninja-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/disputeninja-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/disputeninja/errors/disputeninja-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/disputeninja-problem-types.yml
- group: design
  href: https://artifacts.apis.io/disputeninja/conformance/disputeninja-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disputeninja-conformance.yml
- group: other
  href: https://artifacts.apis.io/disputeninja/overlays/disputeninja-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/disputeninja-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/disputeninja/a2a/disputeninja-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/disputeninja-a2a.yml
- group: build
  href: https://artifacts.apis.io/disputeninja/mcp/disputeninja-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/disputeninja-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/disputeninja/mcp/disputeninja-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/disputeninja-mcp.yml
- group: agent
  href: https://artifacts.apis.io/disputeninja/well-known/disputeninja-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/disputeninja-well-known.yml
- group: other
  href: https://artifacts.apis.io/disputeninja/hosts/disputeninja-hosts.yml
  title: ''
  type: Hosts
  url: hosts/disputeninja-hosts.yml
- group: build
  href: https://artifacts.apis.io/disputeninja/integrations/disputeninja-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/disputeninja-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/disputeninja/vendors/disputeninja-vendors.yml
  title: ''
  type: Vendors
  url: vendors/disputeninja-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.disputeninja.io/integrations/adyen
- group: auth
  href: https://artifacts.apis.io/disputeninja/authentication/disputeninja-authentication.yml
  title: ''
  type: Authentication
  url: authentication/disputeninja-authentication.yml
- group: auth
  href: https://artifacts.apis.io/disputeninja/security/disputeninja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disputeninja-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://disputeninja.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.disputeninja.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.disputeninja.io/api-reference/authentication
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.disputeninja.io/llms.txt
- group: start
  title: ''
  type: Login
  url: https://app.disputeninja.io/
- group: company
  title: ''
  type: Blog
  url: https://disputeninja.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://disputeninja.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://disputeninja.ai/terms-conditions
- group: operate
  title: ''
  type: Support
  url: mailto:support@disputeninja.io
created: '2026-12-15'
description: DisputeNinja is an AI platform for chargeback teams, backed by Y Combinator. It automates evidence collection through API integrations with payment processors (Adyen, Airwallex, Elavon, Maverick, Nexio, OpenPay) and browser agents, drafts AI-assisted dispute narratives, and generates responses tailored to each card network or issuer to raise win rates. Its REST API lets merchants list and retrieve disputes, list dispute files, and submit JSON or file evidence for a case.
image: https://framerusercontent.com/images/FJgEFjagWgflWDFbuvTefRJDjs.png
json_schemas:
- name: DisputeEvidence
  property_count: 2
  slug: disputeninja-dispute-evidence
- name: Dispute
  property_count: 10
  slug: disputeninja-dispute
- name: EvidenceResponse
  property_count: 3
  slug: disputeninja-evidence-response
- name: File
  property_count: 7
  slug: disputeninja-file
- name: FileUploadResponse
  property_count: 4
  slug: disputeninja-file-upload-response
jsonld:
- class_count: 6
  name: Disputeninja Context
  property_count: 21
  slug: disputeninja-context
layout: provider
mcp_servers:
- description: Hosted documentation MCP server for DisputeNinja (served by its Mintlify docs platform). It searches and reads the DisputeNinja docs and accepts docs feedback; it does NOT call the DisputeNinja disput
  name: DisputeNinja Docs MCP
  slug: disputeninja
modified: '2026-12-15'
name: DisputeNinja
nav: Providers
network: true
overview: 'DisputeNinja publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Disputes API and Files API. Tagged areas include Chargebacks, Disputes, Payments, Fraud Prevention, and Artificial Intelligence.


  The DisputeNinja catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DisputeNinja''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 26 more developer resources.'
plans:
- name: DisputeNinja Plans Pricing
  plan_count: 0
  slug: disputeninja-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: DisputeNinja Rate Limits
  slug: disputeninja-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: DisputeNinja API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: disputeninja-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 19.5
      score: 17.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.8
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DisputeNinja Authentication
  slug: disputeninja-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DisputeNinja Domain Security
  slug: disputeninja-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: disputeninja
tags:
- Chargebacks
- Disputes
- Payments
- Fraud Prevention
- Artificial Intelligence
- Fintech
- Company
website: https://disputeninja.ai/
---
