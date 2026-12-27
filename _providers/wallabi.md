---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wallabi Agentic Access
  operation_count: 6
  slug: wallabi-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- baseURL: https://www.wallabi.ai
  baseurl_source: declared
  description: Articles, documentation pages, and services.
  name: Wallabi Content API
  slug: wallabi-content-api
- baseURL: https://www.wallabi.ai
  baseurl_source: declared
  description: API discovery.
  name: Wallabi Meta API
  slug: wallabi-meta-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/wallabi/agentic-access/wallabi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wallabi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/wallabi/rate-limits/wallabi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wallabi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wallabi/rules/wallabi-rules.yml
  title: ''
  type: Spectral
  url: rules/wallabi-rules.yml
- group: design
  href: https://artifacts.apis.io/wallabi/json-ld/wallabi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wallabi-context.jsonld
- group: design
  href: https://artifacts.apis.io/wallabi/vocabulary/wallabi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wallabi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wallabi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wallabi/data-model/wallabi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wallabi-data-model.yml
- group: design
  href: https://artifacts.apis.io/wallabi/conventions/wallabi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wallabi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wallabi/authentication/wallabi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wallabi-authentication.yml
- group: operate
  href: https://artifacts.apis.io/wallabi/lifecycle/wallabi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/wallabi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wallabi/lifecycle/wallabi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wallabi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wallabi/errors/wallabi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wallabi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wallabi/errors/wallabi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wallabi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wallabi/conformance/wallabi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wallabi-conformance.yml
- group: other
  href: https://artifacts.apis.io/wallabi/overlays/wallabi-website-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wallabi-website-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wallabi/llms/wallabi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wallabi-llms.txt
- group: agent
  href: https://artifacts.apis.io/wallabi/well-known/wallabi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wallabi-well-known.yml
- group: other
  href: https://artifacts.apis.io/wallabi/hosts/wallabi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wallabi-hosts.yml
- group: build
  href: https://artifacts.apis.io/wallabi/integrations/wallabi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wallabi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wallabi/vendors/wallabi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wallabi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wallabi/security/wallabi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallabi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wallabi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wallabi.ai/docs/app
- group: docs
  title: ''
  type: APIReference
  url: https://www.wallabi.ai/docs/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wallabi.ai/docs/app/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.wallabi.ai/articles
- group: operate
  title: ''
  type: Support
  url: https://www.wallabi.ai/contact
- group: start
  title: ''
  type: Login
  url: https://app.wallabi.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wallabi.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wallabi.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gowallabi
- group: other
  title: ''
  type: X
  url: https://x.com/GoWallabi
created: '2026-12-24'
description: 'Wallabi is a San Diego-based AI strategy and implementation firm, founded in 2023 by leaders from Tableau, Salesforce and Google, that helps organizations turn AI into a business operating model through executive workshops, services and its Wallabi experience platform for building data apps: interactive dashboards, analytical tools and custom workflows that connect directly to a customer''s own data. It originated as an AI-driven analytics tool for non-technical marketing, sales and growth teams integrating with HubSpot, Salesforce and Google Analytics, and publishes a read-only public JSON website API with an OpenAPI description and llms.txt.'
image: https://www.wallabi.ai/og-image.png
json_schemas:
- name: ApiIndex
  property_count: 7
  slug: wallabi-api-index
- name: ApiVersions
  property_count: 3
  slug: wallabi-api-versions
- name: Article
  property_count: 9
  slug: wallabi-article
- name: DocPage
  property_count: 5
  slug: wallabi-doc-page
- name: Service
  property_count: 7
  slug: wallabi-service
jsonld:
- class_count: 7
  name: Wallabi Context
  property_count: 29
  slug: wallabi-context
layout: provider
modified: '2026-12-24'
name: Wallabi
nav: Providers
network: true
overview: 'Wallabi publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Content API and Meta API. Tagged areas include Company, Artificial Intelligence, AI Strategy, Analytics, and Business Intelligence.


  The Wallabi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wallabi''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, and 26 more developer resources.'
plans:
- name: Wallabi Plans Pricing
  plan_count: 0
  slug: wallabi-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Wallabi Rate Limits
  slug: wallabi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Wallabi API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: wallabi-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 49.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.11
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 77.0
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Wallabi Authentication
  slug: wallabi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wallabi Domain Security
  slug: wallabi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: wallabi-browse-content
  slug: wallabi-browse-content
  url: https://artifacts.apis.io/wallabi/skills/wallabi-browse-content.md
slug: wallabi
tags:
- Company
- Artificial Intelligence
- AI Strategy
- Analytics
- Business Intelligence
- Data Apps
- Consulting
website: https://www.wallabi.ai/
---
