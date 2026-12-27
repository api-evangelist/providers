---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.commonspecs.com
  baseurl_source: declared
  description: Bearer-token REST API for resolving, searching and comparing products and services in the commonspecs specifications database, with endpoints such as /v1/get_product, /v1/search_products and /v1/compa
  name: commonspecs API
  slug: commonspecs-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/commonspecs-com/plans/commonspecs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commonspecs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commonspecs-com/rules/commonspecs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/commonspecs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/commonspecs-com/json-ld/commonspecs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/commonspecs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/commonspecs-com/vocabulary/commonspecs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/commonspecs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/commonspecs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/commonspecs-com/data-model/commonspecs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/commonspecs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/commonspecs-com/conventions/commonspecs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commonspecs-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/commonspecs-com/authentication/commonspecs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commonspecs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/commonspecs-com/lifecycle/commonspecs-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commonspecs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commonspecs-com/errors/commonspecs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/commonspecs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/commonspecs-com/conformance/commonspecs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commonspecs-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/commonspecs-com/overlays/commonspecs-com-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/commonspecs-com-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/commonspecs-com/mcp/commonspecs-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/commonspecs-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/commonspecs-com/mcp/commonspecs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commonspecs-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/commonspecs-com/hosts/commonspecs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commonspecs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/commonspecs-com/vendors/commonspecs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commonspecs-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/commonspecs-com/packages/commonspecs-com-packages.yml
  title: ''
  type: SDKs
  url: packages/commonspecs-com-packages.yml
- group: build
  href: https://artifacts.apis.io/commonspecs-com/packages/commonspecs-com-packages.yml
  title: ''
  type: Packages
  url: packages/commonspecs-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/commonspecs-com/security/commonspecs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commonspecs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commonspecs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://commonspecs.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://commonspecs.com/docs/api/
- group: company
  title: ''
  type: Blog
  url: https://commonspecs.com/articles/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commonspecs
- group: start
  title: ''
  type: SignUp
  url: https://commonspecs.com/account/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commonspecs.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commonspecs.com/privacy/
- group: other
  title: ''
  type: CompanyInformation
  url: https://commonspecs.com/legal/
- group: commercial
  href: https://artifacts.apis.io/commonspecs-com/terms/commonspecs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commonspecs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commonspecs-com/privacy/commonspecs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commonspecs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commonspecs-com/eligibility/commonspecs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commonspecs-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commonspecs-com/ai-preferences/commonspecs-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commonspecs-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/commonspecs-com/data-license/commonspecs-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commonspecs-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/commonspecs/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://commonspecs.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://commonspecs.com/.well-known/skills/index.json
created: '2026-11-04'
description: commonspecs is a live product and service specifications database built for AI agents, operated by YNOTS sp. z o.o. (Krakow, Poland). It lets agents find, compare and recommend products on objective, evidence-backed specs with confidence scores, current prices and regional availability, instead of answering from stale model memory. It is delivered as an agent skill (commonspecs/skills), a remote MCP server at https://api.commonspecs.com/mcp, and a bearer-token REST API (get_product, search_products, compare_products).
image: https://commonspecs.com/favicon.svg
json_schemas:
- name: PostV1GetProductRequest
  property_count: 1
  slug: commonspecs-com-post-v1-get-product-request
jsonld:
- class_count: 1
  name: Commonspecs Com Context
  property_count: 1
  slug: commonspecs-com-context
layout: provider
mcp_servers:
- description: commonspecs documents a remote (streamable HTTP) MCP server at https://api.commonspecs.com/mcp that signs in with OAuth and exposes the same five tools as the REST API (get_product, search_products, c
  name: commonspecs MCP server
  slug: commonspecs-mcp-server
modified: '2026-11-04'
name: commonspecs
nav: Providers
network: true
overview: 'commonspecs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Data, Product Specifications, Price Comparison, and AI Agents.


  The commonspecs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  commonspecs'' developer surface includes authentication, documentation, API reference, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: commonspecs Plans Pricing
  plan_count: 1
  slug: commonspecs-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: commonspecs Rate Limits
  slug: commonspecs-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: commonspecs API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: commonspecs-com-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 36.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.29
  coverage:
    artifact_dirs: 32
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 39.0
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: commonspecs Authentication
  slug: commonspecs-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: commonspecs Domain Security
  slug: commonspecs-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: commonspecs-look-up-a-product
  slug: commonspecs-com-look-up-a-product
  url: https://artifacts.apis.io/commonspecs-com/skills/commonspecs-com-look-up-a-product.md
- name: commonspecs
  slug: commonspecs-com-provider-skill
  url: https://artifacts.apis.io/commonspecs-com/skills/commonspecs-com-provider-skill.md
slug: commonspecs-com
tags:
- Company
- Product Data
- Product Specifications
- Price Comparison
- AI Agents
- MCP
- Agent Skills
- E-Commerce
website: https://commonspecs.com/
---
