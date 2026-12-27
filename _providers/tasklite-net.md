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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 32.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: TaskLite provides a REST API documented at https://tasklite.net/docs
  name: TaskLite API
  slug: tasklite-api
- description: 'TaskLite API as documented publicly: 39 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: TaskLite API
  slug: tasklite-net-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/tasklite-net/plans/tasklite-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tasklite-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tasklite-net/rules/tasklite-net-rules.yml
  title: ''
  type: Spectral
  url: rules/tasklite-net-rules.yml
- group: design
  href: https://artifacts.apis.io/tasklite-net/json-ld/tasklite-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tasklite-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/tasklite-net/vocabulary/tasklite-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tasklite-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tasklite-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tasklite-net/data-model/tasklite-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tasklite-net-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://tasklite.net/security
- group: auth
  href: https://artifacts.apis.io/tasklite-net/authentication/tasklite-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tasklite-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/tasklite-net/conformance/tasklite-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tasklite-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tasklite-net/llms/tasklite-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tasklite-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/tasklite-net/well-known/tasklite-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tasklite-net-security.txt
- group: agent
  href: https://artifacts.apis.io/tasklite-net/well-known/tasklite-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tasklite-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/tasklite-net/hosts/tasklite-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tasklite-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/tasklite-net/vendors/tasklite-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tasklite-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/tasklite-net/packages/tasklite-net-packages.yml
  title: ''
  type: SDKs
  url: packages/tasklite-net-packages.yml
- group: build
  href: https://artifacts.apis.io/tasklite-net/packages/tasklite-net-packages.yml
  title: ''
  type: Packages
  url: packages/tasklite-net-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/shimon-ks/tasklite-mcp/releases
- group: company
  title: ''
  type: Blog
  url: https://tasklite.net/he/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://tasklite.net/docs/guides/connector-from-cursor-codex-desktop
- group: auth
  href: https://artifacts.apis.io/tasklite-net/security/tasklite-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tasklite-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tasklite-net/security/tasklite-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tasklite-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tasklite.net/
- group: docs
  title: ''
  type: Documentation
  url: https://tasklite.net/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tasklite.net/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tasklite.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tasklite.net/terms
- group: company
  title: ''
  type: About
  url: https://tasklite.net/about
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are JavaScript-rendered and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://api.tasklite.net/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: TaskLite is a business operations platform that integrates project management, CRM, HR, approvals, and AI tools into a single system. It offers a free‑forever tier and aims to simplify workflows for organizations of any size, providing customizable automation and seamless integration with existing tools.
image: https://tasklite.net/og-default.png
json_schemas:
- name: GetAppsAppApiOrdersResponse
  property_count: 4
  slug: tasklite-net-get-apps-app-api-orders-response
- name: PostAppsGymApiSetsBatchRequest
  property_count: 1
  slug: tasklite-net-post-apps-gym-api-sets-batch-request
- name: PostAppsPortalApiBookingsRequest
  property_count: 4
  slug: tasklite-net-post-apps-portal-api-bookings-request
- name: PostAppsWebsiteApiLeadsRequest
  property_count: 4
  slug: tasklite-net-post-apps-website-api-leads-request
- name: PostAuthGoogleExternalRequest
  property_count: 2
  slug: tasklite-net-post-auth-google-external-request
- name: PostAuthRegisterExternalRequest
  property_count: 4
  slug: tasklite-net-post-auth-register-external-request
jsonld:
- class_count: 18
  name: Tasklite Net Context
  property_count: 31
  slug: tasklite-net-context
layout: provider
modified: '2026-11-25'
name: TaskLite
nav: Providers
network: true
overview: 'TaskLite is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business, CRM, Project Management, and Artificial Intelligence.


  The TaskLite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TaskLite''s developer surface includes authentication, changelog, engineering blog, getting-started guide, documentation, pricing, and 21 more developer resources.'
plans:
- name: TaskLite Plans Pricing
  plan_count: 3
  slug: tasklite-net-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: TaskLite API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: tasklite-net-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 39.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 48.1
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TaskLite Authentication
  slug: tasklite-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TaskLite Domain Security
  slug: tasklite-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TaskLite Vulnerability Disclosure
  slug: tasklite-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tasklite-net
tags:
- Business
- CRM
- Project Management
- Artificial Intelligence
website: https://tasklite.net/
---
