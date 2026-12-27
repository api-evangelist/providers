---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Searcherries offers an AI‑powered SEO platform with endpoints for tracking AI visibility, competitor mentions, and brand presence. Documentation is available at the developer portal.
  name: Searcherries API
  slug: searcherries-api
- baseURL: https://app.searcherries.com
  baseurl_source: declared
  description: 'Searcherries API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Searcherries API
  slug: searcherries-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/searcherries-com/capabilities/searcherries-com-capability-edges.yml
  title: Searcherries Business Capability Map
  type: CapabilityMap
  url: capabilities/searcherries-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/searcherries-com/plans/searcherries-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/searcherries-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/searcherries-com/rules/searcherries-com-rules.yml
  title: ''
  type: Spectral
  url: rules/searcherries-com-rules.yml
- group: design
  href: https://artifacts.apis.io/searcherries-com/json-ld/searcherries-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/searcherries-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/searcherries-com/vocabulary/searcherries-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/searcherries-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/searcherries-com/data-model/searcherries-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/searcherries-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/searcherries-com/cli/searcherries-com-cli.yml
  title: ''
  type: CLI
  url: cli/searcherries-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/searcherries-com/authentication/searcherries-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/searcherries-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/searcherries-com/conformance/searcherries-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/searcherries-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/searcherries-com/well-known/searcherries-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/searcherries-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/searcherries-com/hosts/searcherries-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searcherries-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/searcherries-com/vendors/searcherries-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/searcherries-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.searcherries.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://searcherries.com/docs/reference/glossary
- group: start
  title: ''
  type: GettingStarted
  url: https://searcherries.com/docs/getting-started/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Searcherries
- group: auth
  href: https://artifacts.apis.io/searcherries-com/security/searcherries-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searcherries-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searcherries.com/
- group: docs
  title: ''
  type: Documentation
  url: https://searcherries.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searcherries.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://searcherries.com/terms
- group: company
  title: ''
  type: Blog
  url: https://searcherries.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://searcherries.com/pricing
coverage:
  checked: '2026-11-24'
  detail: Main documentation pages are rendered by JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://searcherries.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Searcherries provides an AI-powered SEO platform for small businesses, SaaS companies, and marketing agencies. It offers tools to track AI visibility across major AI models, analyze competitor mentions, and improve brand presence in AI search results. Users can connect data sources like Google Search Console and Bing Webmaster Tools, and leverage connectors for AI assistants such as ChatGPT and Claude. The service includes a free tier, paid plans starting at $10/month, and a learning center with documentation and tutorials.
image: https://searcherries.com/images/social/og-image.png
json_schemas:
- name: GetApiV1ProjectsProjectidResponse
  property_count: 3
  slug: searcherries-com-get-api-v1-projects-projectid-response
- name: GetApiV1ProjectsResponse
  property_count: 5
  slug: searcherries-com-get-api-v1-projects-response
- name: GetProjectsProjectActionPlanResponse
  property_count: 4
  slug: searcherries-com-get-projects-project-action-plan-response
- name: GetProjectsProjectAnswersResponse
  property_count: 9
  slug: searcherries-com-get-projects-project-answers-response
- name: GetProjectsProjectResponse
  property_count: 10
  slug: searcherries-com-get-projects-project-response
- name: GetProjectsResponse
  property_count: 12
  slug: searcherries-com-get-projects-response
jsonld:
- class_count: 6
  name: Searcherries Com Context
  property_count: 40
  slug: searcherries-com-context
layout: provider
modified: '2026-11-23'
name: Searcherries
nav: Providers
network: true
overview: 'Searcherries is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Marketing, Software-as-a-Service, and Small Business.


  The Searcherries catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Searcherries'' developer surface includes CLI, authentication, API reference, getting-started guide, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Searcherries Plans Pricing
  plan_count: 4
  slug: searcherries-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Searcherries API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: searcherries-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 38.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.12
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Searcherries Authentication
  slug: searcherries-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Searcherries Domain Security
  slug: searcherries-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: searcherries-com
tags:
- Artificial Intelligence
- SEO
- Marketing
- Software-as-a-Service
- Small Business
website: https://searcherries.com/
---
