---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: ReachSocial Agentic Access
  operation_count: 27
  slug: reachsocial-dev-agentic-access
  summary_line: 27 operations · 20 acting
api_count: 1
apis:
- baseURL: https://reachsocial.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Catalog API from ReachSocial — 1 operation(s) for catalog.
  name: ReachSocial Catalog API
  slug: reachsocial-dev-catalog-api
- baseURL: https://reachsocial.dev
  baseurl_source: declared
  description: The Jobs API from ReachSocial — 2 operation(s) for jobs.
  name: ReachSocial Jobs API
  slug: reachsocial-dev-jobs-api
- baseURL: https://reachsocial.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Operations API from ReachSocial — 2 operation(s) for operations.
  name: ReachSocial Operations API
  slug: reachsocial-dev-operations-api
- baseURL: https://reachsocial.dev
  baseurl_source: declared
  description: The Owner API from ReachSocial — 1 operation(s) for owner.
  name: ReachSocial Owner API
  slug: reachsocial-dev-owner-api
- baseURL: https://reachsocial.dev
  baseurl_source: declared
  description: The Payments API from ReachSocial — 1 operation(s) for payments.
  name: ReachSocial Payments API
  slug: reachsocial-dev-payments-api
- baseURL: https://reachsocial.dev
  baseurl_source: declared
  description: The Resolve API from ReachSocial — 1 operation(s) for resolve.
  name: ReachSocial Resolve API
  slug: reachsocial-dev-resolve-api
- baseURL: https://reachsocial.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The Services API from ReachSocial — 19 operation(s) for services.
  name: ReachSocial Services API
  slug: reachsocial-dev-services-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/agentic-access/reachsocial-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reachsocial-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reachsocial-dev/plans/reachsocial-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reachsocial-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/rules/reachsocial-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/reachsocial-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/json-ld/reachsocial-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reachsocial-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/vocabulary/reachsocial-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reachsocial-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/data-model/reachsocial-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reachsocial-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/conventions/reachsocial-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reachsocial-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/conventions/reachsocial-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reachsocial-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reachsocial-dev/authentication/reachsocial-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reachsocial-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/lifecycle/reachsocial-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reachsocial-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/errors/reachsocial-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reachsocial-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reachsocial-dev/conformance/reachsocial-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reachsocial-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/llms/reachsocial-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reachsocial-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/mcp/reachsocial-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reachsocial-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reachsocial-dev/well-known/reachsocial-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reachsocial-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/hosts/reachsocial-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reachsocial-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/vendors/reachsocial-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reachsocial-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reachsocial.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reachsocial.dev/legal/privacy
- group: auth
  href: https://artifacts.apis.io/reachsocial-dev/security/reachsocial-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reachsocial-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reachsocial.dev
- group: docs
  title: ''
  type: Documentation
  url: https://reachsocial.dev/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://reachsocial.dev/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://reachsocial.dev/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://reachsocial.dev/status.json
- group: commercial
  href: https://artifacts.apis.io/reachsocial-dev/terms/reachsocial-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reachsocial-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/privacy/reachsocial-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reachsocial-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reachsocial-dev/eligibility/reachsocial-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reachsocial-dev-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/reachsocial-dev/data-license/reachsocial-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reachsocial-dev-data-license.yml
created: '2026-11-06'
description: ReachSocial provides a provider‑neutral public social data API that aggregates profiles, posts, feeds, and media from major platforms such as Instagram, X (formerly Twitter), and TikTok. Users can query normalized metadata and source media URLs via a paid, pay‑per‑request model using USDC on the Base mainnet. The service offers a catalog of executable endpoints, a detailed OpenAPI specification, and status information, enabling developers to integrate social content without handling individual platform APIs.
json_schemas:
- name: ExecuteRequest
  property_count: 1
  slug: reachsocial-dev-execute-request
- name: Instagram Profile Posts request
  property_count: 1
  slug: reachsocial-dev-instagram-feed-input
- name: Instagram Highlight request
  property_count: 1
  slug: reachsocial-dev-instagram-highlight-input
- name: JobStatus
  property_count: 7
  slug: reachsocial-dev-job-status
- name: TikTok Profile Videos request
  property_count: 1
  slug: reachsocial-dev-tiktok-feed-input
- name: X Public Posts request
  property_count: 1
  slug: reachsocial-dev-xfeed-input
- name: YouTube Channel Videos request
  property_count: 1
  slug: reachsocial-dev-youtube-feed-input
jsonld:
- class_count: 32
  name: Reachsocial Dev Context
  property_count: 54
  slug: reachsocial-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at reachsocial.dev.
  name: ReachSocial MCP Server
  slug: reachsocial-dev-mcp-yml
modified: '2026-11-06'
name: ReachSocial
nav: Providers
network: true
overview: 'ReachSocial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Jobs API, Operations API, and 4 more. Tagged areas include Social, Data, Public, and Payments.


  The ReachSocial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReachSocial''s developer surface includes authentication, documentation, API reference, pricing, and 26 more developer resources.'
plans:
- name: ReachSocial Plans Pricing
  plan_count: 1
  slug: reachsocial-dev-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ReachSocial API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 5
  slug: reachsocial-dev-rules
scopes:
- name: ReachSocial Scopes
  scope_count: 0
  slug: reachsocial-dev-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.82
  coverage:
    artifact_dirs: 32
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 30.4
    discoverability: 73.3
    operational_transparency: 14.3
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
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ReachSocial Authentication
  slug: reachsocial-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: ReachSocial Domain Security
  slug: reachsocial-dev-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: list-services
  slug: reachsocial-dev-list-services
- name: resolve
  slug: reachsocial-dev-resolve
slug: reachsocial-dev
tags:
- Social
- Data
- Public
- Payments
website: https://reachsocial.dev
---
