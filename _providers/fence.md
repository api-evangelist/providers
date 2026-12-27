---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: partial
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
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Fence Agentic Access
  operation_count: 12
  slug: fence-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://dev-api.fence.finance
  baseurl_source: declared
  description: Obtain a bearer access token for a machine-to-machine integration.
  name: Fence Authentication API
  slug: fence-authentication-api
- baseURL: https://dev-api.fence.finance
  baseurl_source: declared
  description: Monitor declaration runs and per-asset results.
  name: Fence Declaration monitoring API
  slug: fence-declaration-monitoring-api
- baseURL: https://dev-api.fence.finance
  baseurl_source: declared
  description: Register supporting documents and inspect upload status.
  name: Fence Documents API
  slug: fence-documents-api
- baseURL: https://dev-api.fence.finance
  baseurl_source: declared
  description: Validate or submit payment transactions in bulk.
  name: Fence Payments API
  slug: fence-payments-api
- baseURL: https://dev-api.fence.finance
  baseurl_source: declared
  description: Create and process asset portfolio declarations.
  name: Fence Portfolio declarations API
  slug: fence-portfolio-declarations-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/fence/agentic-access/fence-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fence-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fence/rules/fence-rules.yml
  title: ''
  type: Spectral
  url: rules/fence-rules.yml
- group: design
  href: https://artifacts.apis.io/fence/json-ld/fence-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fence-context.jsonld
- group: design
  href: https://artifacts.apis.io/fence/vocabulary/fence-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fence-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fence/data-model/fence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fence-data-model.yml
- group: design
  href: https://artifacts.apis.io/fence/conventions/fence-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fence-conventions.yml
- group: design
  href: https://artifacts.apis.io/fence/conventions/fence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fence-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fence/authentication/fence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fence-authentication.yml
- group: design
  href: https://artifacts.apis.io/fence/errors/fence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fence/conformance/fence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fence-conformance.yml
- group: other
  href: https://artifacts.apis.io/fence/overlays/fence-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fence-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fence/llms/fence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fence-llms.txt
- group: agent
  href: https://artifacts.apis.io/fence/well-known/fence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fence-well-known.yml
- group: other
  href: https://artifacts.apis.io/fence/hosts/fence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fence-hosts.yml
- group: other
  href: https://artifacts.apis.io/fence/vendors/fence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fence-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://fence.finance/security
- group: company
  title: ''
  type: Blog
  url: https://fence.finance/blog/8-abf-learnings
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fence.finance/
- group: auth
  href: https://artifacts.apis.io/fence/security/fence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fence.finance/
- group: docs
  title: ''
  type: APIReference
  url: https://fence.finance/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://fence.finance/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fence.finance/privacy/
- group: other
  href: https://artifacts.apis.io/fence/privacy/fence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fence-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fence.finance/.well-known/agent-skills/index.json
created: '2026-10-29'
description: Fence is a tech‑native facility agency for asset‑backed finance, providing real‑time control and transparency for lenders and originators. It builds the operating layer that connects assets such as credit cards, invoices, BNPL purchases, auto loans, leases, and mortgages with capital instantly, enabling faster, cheaper financing while maintaining full traceability and compliance.
image: https://fence.finance/assets/fence_logo.png
json_schemas:
- name: AccessToken
  property_count: 3
  slug: fence-access-token
- name: AsyncPaymentsAccepted
  property_count: 6
  slug: fence-async-payments-accepted
- name: BulkOperationResult
  property_count: 8
  slug: fence-bulk-operation-result
- name: ClientCredentialsTokenRequest
  property_count: 3
  slug: fence-client-credentials-token-request
- name: DealSpecificAsset
  property_count: 3
  slug: fence-deal-specific-asset
- name: DeclarationRunAsset
  property_count: 7
  slug: fence-declaration-run-asset
- name: DeclarationRun
  property_count: 8
  slug: fence-declaration-run
- name: DocumentsResponse
  property_count: 1
  slug: fence-documents-response
- name: PortfolioDeclaration
  property_count: 6
  slug: fence-portfolio-declaration
- name: RegisterDocumentsRequest
  property_count: 1
  slug: fence-register-documents-request
jsonld:
- class_count: 29
  name: Fence Context
  property_count: 71
  slug: fence-context
layout: provider
modified: '2026-10-29'
name: Fence
nav: Providers
network: true
overview: 'Fence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Declaration monitoring API, Documents API, and 2 more. Tagged areas include Company, Fintech, Asset-Backed Finance, and Real-Time.


  The Fence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fence''s developer surface includes authentication, engineering blog, documentation, API reference, support, and 21 more developer resources.'
random_paper: 33
rate_limits:
- limit_count: 0
  name: Fence Rate Limits
  slug: fence-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Fence API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: fence-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.03
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 35.6
    contract_quality: 71.7
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fence/fence-2026-11-03T131927.png
security:
- kind: authentication
  name: Fence Authentication
  slug: fence-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fence Domain Security
  slug: fence-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: authentication
  slug: fence-authentication-skill
  url: https://artifacts.apis.io/fence/skills/fence-authentication-skill.md
- name: declaration-monitoring
  slug: fence-declaration-monitoring-skill
  url: https://artifacts.apis.io/fence/skills/fence-declaration-monitoring-skill.md
- name: documents
  slug: fence-documents-skill
  url: https://artifacts.apis.io/fence/skills/fence-documents-skill.md
- name: payments
  slug: fence-payments-skill
  url: https://artifacts.apis.io/fence/skills/fence-payments-skill.md
- name: portfolio-declarations
  slug: fence-portfolio-declarations-skill
  url: https://artifacts.apis.io/fence/skills/fence-portfolio-declarations-skill.md
slug: fence
tags:
- Company
- Fintech
- Asset-Backed Finance
- Real-Time
website: https://fence.finance/
---
