---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: lovefengis-com Agentic Access
  operation_count: 8
  slug: lovefengis-com-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://lovefengis.com
  baseurl_source: declared
  description: Several reads in one request
  name: lovefengis-com Batch API
  slug: lovefengis-com-batch-api
- baseURL: https://lovefengis.com
  baseurl_source: declared
  conformant_ops: 5
  description: Services and prices
  name: lovefengis-com Catalog API
  slug: lovefengis-com-catalog-api
- baseURL: https://lovefengis.com
  baseurl_source: declared
  description: Asynchronous exports (202 Accepted, then poll)
  name: lovefengis-com Jobs API
  slug: lovefengis-com-jobs-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/lovefengis-com/capabilities/lovefengis-com-capability-edges.yml
  title: lovefengis-com Business Capability Map
  type: CapabilityMap
  url: capabilities/lovefengis-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lovefengis-com/agentic-access/lovefengis-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lovefengis-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lovefengis-com/rate-limits/lovefengis-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lovefengis-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lovefengis-com/rules/lovefengis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lovefengis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lovefengis-com/json-ld/lovefengis-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lovefengis-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lovefengis-com/vocabulary/lovefengis-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lovefengis-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lovefengis-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lovefengis-com/data-model/lovefengis-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lovefengis-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/lovefengis-com/cli/lovefengis-com-cli.yml
  title: ''
  type: CLI
  url: cli/lovefengis-com-cli.yml
- group: design
  href: https://artifacts.apis.io/lovefengis-com/conventions/lovefengis-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lovefengis-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lovefengis-com/conventions/lovefengis-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lovefengis-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lovefengis-com/security/lovefengis-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lovefengis-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lovefengis-com/lifecycle/lovefengis-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lovefengis-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lovefengis-com/errors/lovefengis-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lovefengis-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lovefengis-com/conformance/lovefengis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lovefengis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lovefengis-com/llms/lovefengis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lovefengis-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lovefengis-com/a2a/lovefengis-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lovefengis-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/lovefengis-com/mcp/lovefengis-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lovefengis-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lovefengis-com/mcp/lovefengis-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lovefengis-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lovefengis-com/well-known/lovefengis-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lovefengis-com-security.txt
- group: auth
  href: https://artifacts.apis.io/lovefengis-com/well-known/lovefengis-com-sandbox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lovefengis-com-sandbox-security.txt
- group: auth
  href: https://artifacts.apis.io/lovefengis-com/well-known/lovefengis-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lovefengis-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/lovefengis-com/well-known/lovefengis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lovefengis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lovefengis-com/hosts/lovefengis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lovefengis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lovefengis-com/vendors/lovefengis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lovefengis-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/lovefengis-com/packages/lovefengis-com-packages.yml
  title: ''
  type: SDKs
  url: packages/lovefengis-com-packages.yml
- group: build
  href: https://artifacts.apis.io/lovefengis-com/packages/lovefengis-com-packages.yml
  title: ''
  type: Packages
  url: packages/lovefengis-com-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://lovefengis.com/gelistirici/sandbox
- group: auth
  href: https://artifacts.apis.io/lovefengis-com/security/lovefengis-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lovefengis-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lovefengis-com/security/lovefengis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lovefengis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lovefengis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lovefengis.com/index.md
- group: docs
  title: ''
  type: APIReference
  url: https://lovefengis.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://lovefengis.com/hizmetler
- group: company
  title: ''
  type: Blog
  url: https://lovefengis.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/systemonster
- group: commercial
  title: ''
  type: Pricing
  url: https://lovefengis.com/hizmetler
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lovefengis.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lovefengis.com/.well-known/skills/index.json
created: '2026-10-30'
description: lovefengis provides digital advertising management and SEO services for businesses across Turkey. The company offers campaign creation and management on Google, Meta, and emerging ChatGPT Ads platforms, as well as technical SEO audits, on‑page optimization, and AI‑assisted content creation. Services are delivered remotely with free 15‑minute consultations, transparent pricing, and ongoing performance reporting. The platform also exposes a public OpenAPI specification at /openapi.json for programmatic access to its service catalog.
image: https://lovefengis.com/logo-1024.png
json_schemas:
- name: BatchResponse
  property_count: 1
  slug: lovefengis-com-batch-response
- name: JobRequest
  property_count: 3
  slug: lovefengis-com-job-request
- name: Meta
  property_count: 8
  slug: lovefengis-com-meta
- name: PriceWithService
  property_count: 10
  slug: lovefengis-com-price-with-service
- name: Service
  property_count: 6
  slug: lovefengis-com-service
- name: ServiceSummary
  property_count: 5
  slug: lovefengis-com-service-summary
jsonld:
- class_count: 8
  name: Lovefengis Com Context
  property_count: 25
  slug: lovefengis-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at lovefengis.com.
  name: lovefengis-com MCP Server
  slug: lovefengis-com-mcp-yml
modified: '2026-10-30'
name: lovefengis-com
nav: Providers
network: true
overview: 'lovefengis-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Batch API, Catalog API, and Jobs API. Tagged areas include Company, Digital Marketing, SEO, Advertising, and Web Services.


  The lovefengis-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  lovefengis-com''s developer surface includes CLI, sandbox, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: lovefengis-com Plans Pricing
  plan_count: 0
  slug: lovefengis-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: lovefengis-com Rate Limits
  slug: lovefengis-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: lovefengis-com API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: lovefengis-com-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.43
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - turkey
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lovefengis-com/lovefengis-com-2026-11-03T135056.png
security:
- kind: authentication
  name: lovefengis-com Authentication
  slug: lovefengis-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: lovefengis-com Domain Security
  slug: lovefengis-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: lovefengis-com Vulnerability Disclosure
  slug: lovefengis-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lovefengis-com-list-services
  slug: lovefengis-com-list-services
  url: https://artifacts.apis.io/lovefengis-com/skills/lovefengis-com-list-services.md
slug: lovefengis-com
tags:
- Company
- Digital Marketing
- SEO
- Advertising
- Web Services
- Turkey
website: https://lovefengis.com/
---
