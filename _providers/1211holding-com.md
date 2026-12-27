---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: 1211 Agentic Access
  operation_count: 3
  slug: 1211holding-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://1211holding.com
  baseurl_source: declared
  description: The Art API from 1211 — 1 operation(s) for art.
  name: 1211 Art API
  slug: 1211holding-com-art-api
- baseURL: https://1211holding.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Catalog API from 1211 — 1 operation(s) for catalog.
  name: 1211 Catalog API
  slug: 1211holding-com-catalog-api
- baseURL: https://1211holding.com
  baseurl_source: declared
  description: The Designs API from 1211 — 1 operation(s) for designs.
  name: 1211 Designs API
  slug: 1211holding-com-designs-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/1211holding-com/capabilities/1211holding-com-capability-edges.yml
  title: 1211 Business Capability Map
  type: CapabilityMap
  url: capabilities/1211holding-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/1211holding-com/agentic-access/1211holding-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1211holding-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/1211holding-com/rate-limits/1211holding-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1211holding-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1211holding-com/plans/1211holding-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1211holding-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/1211holding-com/rules/1211holding-com-rules.yml
  title: ''
  type: Spectral
  url: rules/1211holding-com-rules.yml
- group: design
  href: https://artifacts.apis.io/1211holding-com/json-ld/1211holding-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/1211holding-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/1211holding-com/vocabulary/1211holding-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/1211holding-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/1211holding-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/1211holding-com/data-model/1211holding-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1211holding-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/1211holding-com/errors/1211holding-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1211holding-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1211holding-com/conformance/1211holding-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1211holding-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/1211holding-com/llms/1211holding-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1211holding-com-llms.txt
- group: build
  href: https://artifacts.apis.io/1211holding-com/mcp/1211holding-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/1211holding-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/1211holding-com/mcp/1211holding-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1211holding-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/1211holding-com/hosts/1211holding-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/1211holding-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/1211holding-com/packages/1211holding-com-packages.yml
  title: ''
  type: SDKs
  url: packages/1211holding-com-packages.yml
- group: build
  href: https://artifacts.apis.io/1211holding-com/packages/1211holding-com-packages.yml
  title: ''
  type: Packages
  url: packages/1211holding-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/1211holding-com/security/1211holding-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1211holding-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1211holding.com/
- group: docs
  title: ''
  type: Documentation
  url: https://1211holding.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://1211holding.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://1211holding.com/make
- group: commercial
  title: ''
  type: Pricing
  url: https://1211holding.com/pricing.php
- group: start
  title: ''
  type: SignUp
  url: https://1211holding.com/signup.php
- group: start
  title: ''
  type: Login
  url: https://1211holding.com/login.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1211holding.com/legal/tos_v1.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1211holding.com/legal/privacy_v1.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/robgundling1211
created: '2026-10-31'
description: 1211 offers a print‑on‑demand service that lets anyone turn any picture into custom shirts, hoodies, hats, tumblers or tote bags. Items are printed one‑at‑a‑time after order, starting at $18, with free shipping to US addresses and no account or minimum required. Users can upload artwork directly or generate it with an AI assistant, receive a unique purchase link, and the company handles production, payment and sales tax.
finops:
- has_sources: true
  method: derived
  name: 1211 Finops
  primary_unit: ''
  service_category: ''
  slug: 1211holding-com-finops
  template: true
image: https://1211holding.com/assets/products/tee.png
json_schemas:
- name: ArtUpload
  property_count: 2
  slug: 1211holding-com-art-upload
- name: Catalog
  property_count: 1
  slug: 1211holding-com-catalog
- name: DesignRequest
  property_count: 2
  slug: 1211holding-com-design-request
- name: Design
  property_count: 2
  slug: 1211holding-com-design
jsonld:
- class_count: 6
  name: 1211Holding Com Context
  property_count: 11
  slug: 1211holding-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at 1211holding.com.
  name: 1211 MCP Server
  slug: 1211holding-com-mcp-yml
modified: '2026-10-31'
name: '1211'
nav: Providers
network: true
overview: '1211 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Art API, Catalog API, and Designs API. Tagged areas include Print on Demand, E-Commerce, Merchandise, and Custom Products.


  The 1211 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  1211''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, and 23 more developer resources.'
plans:
- name: 1211 Plans Pricing
  plan_count: 1
  slug: 1211holding-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 3
  name: 1211 Rate Limits
  slug: 1211holding-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: 1211 API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: 1211holding-com-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.88
  coverage:
    artifact_dirs: 36
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 41.2
    discoverability: 66.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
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
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/1211holding-com/1211holding-com-2026-12-08T090408.png
security:
- kind: authentication
  name: 1211 Authentication
  slug: 1211holding-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: 1211 Domain Security
  slug: 1211holding-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: 1211holding-com-main
  slug: 1211holding-com-main
  url: https://artifacts.apis.io/1211holding-com/skills/1211holding-com-main.md
slug: 1211holding-com
tags:
- Print on Demand
- E-Commerce
- Merchandise
- Custom Products
website: https://1211holding.com/
---
