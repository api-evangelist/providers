---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 3
  name: SpecProof Agentic Access
  operation_count: 84
  slug: specproof-ai-agentic-access
  summary_line: 84 operations · 40 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The admin API from SpecProof — 27 operation(s) for admin.
  name: SpecProof Admin API
  slug: specproof-ai-admin-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Api Keys API from SpecProof — 2 operation(s) for api keys.
  name: SpecProof Api Keys API
  slug: specproof-ai-api-keys-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Auth API from SpecProof — 3 operation(s) for auth.
  name: SpecProof Auth API
  slug: specproof-ai-auth-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Billing API from SpecProof — 6 operation(s) for billing.
  name: SpecProof Billing API
  slug: specproof-ai-billing-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The charting API from SpecProof — 8 operation(s) for charting.
  name: SpecProof Charting API
  slug: specproof-ai-charting-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The generation API from SpecProof — 6 operation(s) for generation.
  name: SpecProof Generation API
  slug: specproof-ai-generation-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Health API from SpecProof — 1 operation(s) for health.
  name: SpecProof Health API
  slug: specproof-ai-health-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The impact API from SpecProof — 8 operation(s) for impact.
  name: SpecProof Impact API
  slug: specproof-ai-impact-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Internal API from SpecProof — 2 operation(s) for internal.
  name: SpecProof Internal API
  slug: specproof-ai-internal-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Mcp API from SpecProof — 1 operation(s) for mcp.
  name: SpecProof MCP API
  slug: specproof-ai-mcp-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Orgs API from SpecProof — 1 operation(s) for orgs.
  name: SpecProof Orgs API
  slug: specproof-ai-orgs-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The requirements API from SpecProof — 6 operation(s) for requirements.
  name: SpecProof Requirements API
  slug: specproof-ai-requirements-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Support API from SpecProof — 1 operation(s) for support.
  name: SpecProof Support API
  slug: specproof-ai-support-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Team API from SpecProof — 3 operation(s) for team.
  name: SpecProof Team API
  slug: specproof-ai-team-api
- baseURL: https://api.specproof.ai
  baseurl_source: declared
  description: The Usage API from SpecProof — 2 operation(s) for usage.
  name: SpecProof Usage API
  slug: specproof-ai-usage-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/specproof-ai/capabilities/specproof-ai-capability-edges.yml
  title: SpecProof Business Capability Map
  type: CapabilityMap
  url: capabilities/specproof-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/specproof-ai/agentic-access/specproof-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/specproof-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/specproof-ai/plans/specproof-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/specproof-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/specproof-ai/rules/specproof-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/specproof-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/specproof-ai/json-ld/specproof-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/specproof-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/specproof-ai/vocabulary/specproof-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/specproof-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/specproof-ai/data-model/specproof-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/specproof-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/specproof-ai/errors/specproof-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/specproof-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/specproof-ai/conformance/specproof-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/specproof-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/specproof-ai/hosts/specproof-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/specproof-ai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://specproof.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.specproof.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.specproof.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.specproof.ai/
- group: auth
  href: https://artifacts.apis.io/specproof-ai/security/specproof-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/specproof-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://specproof.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://specproof.ai/#pricing
created: '2026-11-25'
description: SpecProof provides a platform for creating verified, version‑pinned claim charts for standard‑essential patents. It indexes over 20,000 specifications from 3GPP, IETF, and MPEG, allowing users to map patent claim elements to exact standard clauses with verbatim, character‑by‑character verification. The service offers citation appendices, DOCX export, and a searchable database, aiming to eliminate fabricated citations in patent litigation.
image: https://specproof.ai/icons/specproof-icon-1024.png
json_schemas:
- name: BillingSummary
  property_count: 5
  slug: specproof-ai-billing-summary
- name: ChangePlanResponse
  property_count: 6
  slug: specproof-ai-change-plan-response
- name: LinkCreate
  property_count: 6
  slug: specproof-ai-link-create
- name: QuotaCheckResponse
  property_count: 8
  slug: specproof-ai-quota-check-response
- name: RefineRequest
  property_count: 6
  slug: specproof-ai-refine-request
- name: SuiteRequest
  property_count: 6
  slug: specproof-ai-suite-request
jsonld:
- class_count: 39
  name: Specproof Ai Context
  property_count: 90
  slug: specproof-ai-context
layout: provider
modified: '2026-11-25'
name: SpecProof
nav: Providers
network: true
overview: 'SpecProof publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Admin API, Api Keys API, Auth API, and 12 more. Tagged areas include Company, Patents, Standards, Claim Chart, and Verification.


  The SpecProof catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SpecProof''s developer surface includes support, documentation, pricing, and 14 more developer resources.'
plans:
- name: SpecProof Plans Pricing
  plan_count: 3
  slug: specproof-ai-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: SpecProof API Rules
  rule_count: 35
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 4
  slug: specproof-ai-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 16.6
      score: 5.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.76
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 57.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SpecProof Domain Security
  slug: specproof-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: specproof-ai
tags:
- Company
- Patents
- Standards
- Claim Chart
- Verification
website: https://specproof.ai/
---
