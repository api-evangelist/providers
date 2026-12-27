---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Reworkd Agentic Access
  operation_count: 6
  slug: reworkd-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 7
apis:
- baseURL: https://api.reworkd.dev
  baseurl_source: declared
  description: The Public API from Reworkd, for public.
  name: Reworkd Public API
  slug: reworkd-public-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/reworkd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/reworkd/mcp/reworkd-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/reworkd-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/reworkd/agentic-access/reworkd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reworkd-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reworkd/plans/reworkd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reworkd-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reworkd/rules/reworkd-rules.yml
  title: ''
  type: Spectral
  url: rules/reworkd-rules.yml
- group: design
  href: https://artifacts.apis.io/reworkd/json-ld/reworkd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reworkd-context.jsonld
- group: design
  href: https://artifacts.apis.io/reworkd/vocabulary/reworkd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reworkd-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reworkd/data-model/reworkd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reworkd-data-model.yml
- group: design
  href: https://artifacts.apis.io/reworkd/conventions/reworkd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reworkd-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.reworkd.ai/
- group: design
  href: https://artifacts.apis.io/reworkd/lifecycle/reworkd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reworkd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reworkd/errors/reworkd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reworkd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reworkd/conformance/reworkd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reworkd-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reworkd/llms/reworkd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reworkd-llms.txt
- group: other
  href: https://artifacts.apis.io/reworkd/a2a/reworkd-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/reworkd-a2a.yml
- group: agent
  href: https://artifacts.apis.io/reworkd/mcp/reworkd-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/reworkd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reworkd/well-known/reworkd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reworkd-well-known.yml
- group: other
  href: https://artifacts.apis.io/reworkd/hosts/reworkd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reworkd-hosts.yml
- group: other
  href: https://artifacts.apis.io/reworkd/vendors/reworkd-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reworkd-vendors.yml
- group: build
  href: https://artifacts.apis.io/reworkd/packages/reworkd-packages.yml
  title: ''
  type: SDKs
  url: packages/reworkd-packages.yml
- group: build
  href: https://artifacts.apis.io/reworkd/packages/reworkd-packages.yml
  title: ''
  type: Packages
  url: packages/reworkd-packages.yml
- group: auth
  href: https://artifacts.apis.io/reworkd/authentication/reworkd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reworkd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reworkd/security/reworkd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reworkd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reworkd.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.reworkd.ai/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reworkd.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reworkd.ai/api-reference/public/get-outputs-for-a-scraping-group
- group: company
  title: ''
  type: Blog
  url: https://www.reworkd.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reworkd
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reworkd.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://auth.reworkd.ai/en/login
- group: start
  title: ''
  type: SignUp
  url: https://auth.reworkd.ai/en/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reworkd.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reworkd.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: Reworkd's homepage banner says the product was sunset on February 6, 2025, and its documented Scraping API host api.reworkd.dev now answers 503 while only the Mintlify docs (with embedded OpenAPI fragments) remain online.
  evidence:
  - status: 200
    url: https://www.reworkd.ai/
  - status: 503
    url: https://api.reworkd.dev/api/openapi.json
  - status: 200
    url: https://docs.reworkd.ai/llms.txt
  reason: defunct
  state: none
created: '2026-12-23'
description: Reworkd AI, Inc. (Y Combinator) built an AI web data extraction platform that generated and maintained web scrapers, ran them on managed browsers with captcha and antibot solving, and exposed the scraped, deduplicated outputs through the Reworkd Scraping API and the open-source Harambe scraping SDK. The team also published the open-source AgentGPT and Tarsier projects. Reworkd announced on its website that it would sunset the product on February 6, 2025, and its API host no longer answers.
image: https://reworkd.ai/banner.png
json_schemas:
- name: CookieModel
  property_count: 8
  slug: reworkd-cookie-model
- name: CookieUpsert
  property_count: 7
  slug: reworkd-cookie-upsert
- name: LocalStorage
  property_count: 10
  slug: reworkd-local-storage
- name: LocalStorageUpsert
  property_count: 5
  slug: reworkd-local-storage-upsert
- name: Paginated[Output]
  property_count: 2
  slug: reworkd-paginated-output
- name: ReviewOutputs
  property_count: 0
  slug: reworkd-review-outputs
jsonld:
- class_count: 12
  name: Reworkd Context
  property_count: 46
  slug: reworkd-context
layout: provider
mcp_servers:
- description: Mintlify-hosted documentation MCP server on Reworkd's docs host. It searches and reads the docs; it does not call the Reworkd Scraping API.
  name: Reworkd documentation MCP server
  slug: reworkd-documentation-mcp-server
modified: '2026-12-23'
name: Reworkd
nav: Providers
network: true
overview: 'Reworkd publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Public API. Tagged areas include Company, Web Scraping, Data Extraction, Artificial Intelligence, and AI Agents.


  The Reworkd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reworkd''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Reworkd Plans Pricing
  plan_count: 3
  slug: reworkd-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Reworkd Rate Limits
  slug: reworkd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Reworkd API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: reworkd-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Reworkd Authentication
  slug: reworkd-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Reworkd Domain Security
  slug: reworkd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: export-group-outputs
  slug: reworkd-export-group-outputs
  url: https://artifacts.apis.io/reworkd/skills/reworkd-export-group-outputs.md
slug: reworkd
tags:
- Company
- Web Scraping
- Data Extraction
- Artificial Intelligence
- AI Agents
- Y Combinator
- Defunct
website: https://reworkd.ai
---
