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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: MarkMesh Agentic Access
  operation_count: 67
  slug: markmesh-com-agentic-access
  summary_line: 67 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: 'Trademark holders — the parties on whose behalf marks are filed. Clients are the customer-org''s own contact records (name, address, contact details). Lifecycle is soft-delete only: close + restore, no'
  name: MarkMesh Clients API
  slug: markmesh-com-clients-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: Per-filing status-change subscriptions. When the office reports a phase change, registration, refusal, opposition, or renewal-related event, the watch's recipient receives a notification on the config
  name: MarkMesh Filing watches API
  slug: markmesh-com-filing-watches-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: Filings of a trademark with an office, plus per-class and per-event detail. Office is the source of truth — phase is mirrored, never customer-driven.
  name: MarkMesh Filings API
  slug: markmesh-com-filings-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: Read-only listing of the team members on your organisation. Each row exposes the member's role (admin / member), their join date, and basic identity info (user id, name, email). Adding or removing mem
  name: MarkMesh Membership API
  slug: markmesh-com-membership-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: Your own organisation row. Retrieve its metadata, update settings, close the workspace, or read its activity feed. The API key resolves the target — there is no `organization_id` path parameter and no
  name: MarkMesh Organisation API
  slug: markmesh-com-organisation-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: The Other API from MarkMesh — 7 operation(s) for other.
  name: MarkMesh Other API
  slug: markmesh-com-other-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: 'B2B2B surface for partner organisations that manage other organisations'' workspaces ("managed-orgs") on their behalf. **Reads** live under this tag: list the managed-orgs you have access to, plus thei'
  name: MarkMesh Partner API
  slug: markmesh-com-partner-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: 'Read-only lookup data curated by MarkMesh: Nice Classification classes (goods/services taxonomy), Vienna Codification codes (figurative element taxonomy), the catalogue of supported trademark offices,'
  name: MarkMesh Reference API
  slug: markmesh-com-reference-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: Cross-office trademark search — fans out across USPTO, EUIPO, DPMA, ... in one call. Usual entry point into the domain workflow.
  name: MarkMesh Search API
  slug: markmesh-com-search-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: 'Liveness check and API-key introspection. Both endpoints are integration-readiness staples: `GET /v1/health` for uptime monitoring, `GET /v1/introspect` to verify which key is talking and which organi'
  name: MarkMesh System API
  slug: markmesh-com-system-api
- baseURL: https://api.markmesh.com/v1
  baseurl_source: declared
  description: The trademark records themselves and their optional grouping into portfolios. Trademarks belong to a client and carry one or more filings across jurisdictions. New trademarks are created implicitly vi
  name: MarkMesh Trademarks API
  slug: markmesh-com-trademarks-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/markmesh-com/capabilities/markmesh-com-capability-edges.yml
  title: MarkMesh Business Capability Map
  type: CapabilityMap
  url: capabilities/markmesh-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/markmesh-com/agentic-access/markmesh-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/markmesh-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/markmesh-com/plans/markmesh-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/markmesh-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/markmesh-com/rules/markmesh-com-rules.yml
  title: ''
  type: Spectral
  url: rules/markmesh-com-rules.yml
- group: design
  href: https://artifacts.apis.io/markmesh-com/json-ld/markmesh-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/markmesh-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/markmesh-com/vocabulary/markmesh-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/markmesh-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/markmesh-com/data-model/markmesh-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/markmesh-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/markmesh-com/errors/markmesh-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/markmesh-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/markmesh-com/conformance/markmesh-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/markmesh-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/markmesh-com/llms/markmesh-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/markmesh-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/markmesh-com/well-known/markmesh-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/markmesh-com-security.txt
- group: auth
  href: https://artifacts.apis.io/markmesh-com/well-known/markmesh-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/markmesh-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/markmesh-com/well-known/markmesh-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/markmesh-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/markmesh-com/hosts/markmesh-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/markmesh-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/markmesh-com/vendors/markmesh-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/markmesh-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://markmesh.com/terms
- group: auth
  title: ''
  type: Security
  url: https://markmesh.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://markmesh.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://markmesh.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://markmesh.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://markmesh.com/api/docs
- group: auth
  href: https://artifacts.apis.io/markmesh-com/authentication/markmesh-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/markmesh-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/markmesh-com/security/markmesh-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/markmesh-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/markmesh-com/security/markmesh-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/markmesh-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://markmesh.com/
created: '2026-11-17'
description: MarkMesh provides a unified trademark search and monitoring platform. It aggregates worldwide trademark registers into a single searchable index, allowing law firms, in‑house brand teams, and data partners to query, monitor, and build applications on trademark data. The service offers free search, paid monitoring, and an API for integration with AI agents and other tools.
image: https://markmesh.com/images/og_image.jpg
json_schemas:
- name: activity
  property_count: 3
  slug: markmesh-com-activity
- name: client
  property_count: 3
  slug: markmesh-com-client
- name: filing
  property_count: 4
  slug: markmesh-com-filing
- name: office
  property_count: 3
  slug: markmesh-com-office
- name: organization
  property_count: 3
  slug: markmesh-com-organization
- name: trademark
  property_count: 4
  slug: markmesh-com-trademark
jsonld:
- class_count: 120
  name: Markmesh Com Context
  property_count: 93
  slug: markmesh-com-context
layout: provider
modified: '2026-11-17'
name: MarkMesh
nav: Providers
network: true
overview: 'MarkMesh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Clients API, Filing watches API, Filings API, and 8 more. Tagged areas include Trademark Search, Portfolio Monitoring, and Law Firm Tools.


  The MarkMesh catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarkMesh''s developer surface includes pricing, engineering blog, API reference, authentication, and 21 more developer resources.'
plans:
- name: MarkMesh Plans Pricing
  plan_count: 3
  slug: markmesh-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: MarkMesh API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 14
  slug: markmesh-com-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.88
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 77.9
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/markmesh-com/markmesh-com-2026-12-08T230225.png
security:
- kind: authentication
  name: MarkMesh Authentication
  slug: markmesh-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MarkMesh Domain Security
  slug: markmesh-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MarkMesh Vulnerability Disclosure
  slug: markmesh-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: markmesh-com
tags:
- Trademark Search
- Portfolio Monitoring
- Law Firm Tools
website: https://markmesh.com/
---
