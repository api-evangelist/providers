---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.waydev.co
  baseurl_source: declared
  description: Waydev REST API (v2, https://api.waydev.co/v2) documented on the Archbee-hosted reference at api-docs.waydev.co, covering metrics, dashboard stats, teams and members, incidents, contributors, reposito
  name: Waydev API
  slug: waydev-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/waydev/rate-limits/waydev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/waydev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/waydev/plans/waydev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waydev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/waydev/rules/waydev-rules.yml
  title: ''
  type: Spectral
  url: rules/waydev-rules.yml
- group: design
  href: https://artifacts.apis.io/waydev/json-ld/waydev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/waydev-context.jsonld
- group: design
  href: https://artifacts.apis.io/waydev/vocabulary/waydev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/waydev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/waydev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/waydev/data-model/waydev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/waydev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/waydev/changelog/waydev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/waydev-changelog.yml
- group: design
  href: https://artifacts.apis.io/waydev/conventions/waydev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/waydev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/waydev/authentication/waydev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waydev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/waydev/scopes/waydev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/waydev-scopes.yml
- group: design
  href: https://artifacts.apis.io/waydev/lifecycle/waydev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/waydev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/waydev/errors/waydev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/waydev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/waydev/conformance/waydev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/waydev-conformance.yml
- group: other
  href: https://artifacts.apis.io/waydev/overlays/waydev-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/waydev-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/waydev/llms/waydev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waydev-llms.txt
- group: agent
  href: https://artifacts.apis.io/waydev/llms/waydev-api-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waydev-api-docs-llms.txt
- group: agent
  href: https://artifacts.apis.io/waydev/well-known/waydev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waydev-well-known.yml
- group: other
  href: https://artifacts.apis.io/waydev/hosts/waydev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waydev-hosts.yml
- group: build
  href: https://artifacts.apis.io/waydev/integrations/waydev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/waydev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/waydev/vendors/waydev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waydev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/waydev/security/waydev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waydev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waydev.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.waydev.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.waydev.co/reference
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.waydev.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.waydev.co/reference/getting-started-with-your-api
- group: company
  title: ''
  type: Blog
  url: https://waydev.co/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.waydev.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.waydev.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://waydev.co/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.waydev.co/login
- group: operate
  title: ''
  type: Support
  url: https://waydev.co/contact/
- group: auth
  title: ''
  type: Security
  url: https://waydev.co/security/
- group: company
  title: ''
  type: Newsroom
  url: https://waydev.co/news-and-media-resources/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://waydev.co/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://waydev.co/privacy-policy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/waydevco
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/waydev/
created: '2026-12-24'
description: Waydev (Waydev Inc.) is a Y Combinator-backed engineering intelligence platform that measures software delivery for humans, AI agents and software factories. It tracks DORA, SPACE and developer experience metrics, AI adoption and AI ROI from code to production by connecting to Git providers, project-management and CI/CD tools, and exposes its metrics programmatically through the Waydev API.
image: https://waydev.co/wp-content/uploads/2026/04/waydev-landingpage-og-image.jpg
json_schemas:
- name: GetV2MetricsResponse
  property_count: 3
  slug: waydev-get-v2-metrics-response
jsonld:
- class_count: 1
  name: Waydev Context
  property_count: 3
  slug: waydev-context
layout: provider
modified: '2026-12-24'
name: Waydev
nav: Providers
network: true
overview: 'Waydev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Engineering Intelligence, Developer Productivity, DORA Metrics, and Software Analytics.


  The Waydev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Waydev''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Waydev Plans Pricing
  plan_count: 3
  slug: waydev-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Waydev Rate Limits
  slug: waydev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Waydev API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: waydev-rules
scopes:
- name: Waydev Scopes
  scope_count: 3
  slug: waydev-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 15.1
      score: 36.9
      weight: 0.15
    base: 45.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.14
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Waydev Authentication
  slug: waydev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Waydev Domain Security
  slug: waydev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: waydev-list-available-metrics
  slug: waydev-list-available-metrics
  url: https://artifacts.apis.io/waydev/skills/waydev-list-available-metrics.md
slug: waydev
tags:
- Company
- Engineering Intelligence
- Developer Productivity
- DORA Metrics
- Software Analytics
- AI Adoption
- DevOps
website: https://waydev.co/
---
