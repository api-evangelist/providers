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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Constructable API documentation provides details on authentication, GraphQL, pagination, errors, and permissions for the Constructable platform.
  name: Constructable API
  slug: constructable-api-2
- baseURL: https://api.constructable.ai
  baseurl_source: declared
  description: Constructable API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Constructable API
  slug: constructable-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/constructable/plans/constructable-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/constructable-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/constructable/rules/constructable-rules.yml
  title: ''
  type: Spectral
  url: rules/constructable-rules.yml
- group: design
  href: https://artifacts.apis.io/constructable/json-ld/constructable-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/constructable-context.jsonld
- group: design
  href: https://artifacts.apis.io/constructable/vocabulary/constructable-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/constructable-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/constructable/data-model/constructable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/constructable-data-model.yml
- group: operate
  href: https://artifacts.apis.io/constructable/changelog/constructable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/constructable-changelog.yml
- group: design
  href: https://artifacts.apis.io/constructable/conventions/constructable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/constructable-conventions.yml
- group: auth
  href: https://artifacts.apis.io/constructable/authentication/constructable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/constructable-authentication.yml
- group: design
  href: https://artifacts.apis.io/constructable/conformance/constructable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/constructable-conformance.yml
- group: agent
  href: https://artifacts.apis.io/constructable/llms/constructable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/constructable-llms.txt
- group: agent
  href: https://artifacts.apis.io/constructable/well-known/constructable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/constructable-well-known.yml
- group: other
  href: https://artifacts.apis.io/constructable/hosts/constructable-hosts.yml
  title: ''
  type: Hosts
  url: hosts/constructable-hosts.yml
- group: other
  href: https://artifacts.apis.io/constructable/vendors/constructable-vendors.yml
  title: ''
  type: Vendors
  url: vendors/constructable-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://constructable.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://constructable.ai/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://constructable.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://constructable.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://constructable.ai/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://constructable.ai/whats-new
- group: company
  title: ''
  type: Blog
  url: https://constructable.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://constructable.ai/help/project-setup
- group: auth
  href: https://artifacts.apis.io/constructable/security/constructable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/constructable-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.constructable.ai/
coverage:
  checked: '2026-12-15'
  detail: API documentation pages are rendered via JavaScript and no machine‑readable OpenAPI, GraphQL SDL, or AsyncAPI spec is publicly accessible.
  evidence:
  - status: 200
    url: https://constructable.ai/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Constructable provides AI‑powered construction management software that streamlines project workflows, from pre‑construction bidding and takeoffs to field management, financials, and reporting. The platform offers unlimited users, predictable monthly pricing, and integrations with major accounting systems such as QuickBooks and Sage. It aims to replace legacy construction tools by delivering a unified, cloud‑based solution for contractors, subcontractors, and owners.
image: https://constructable.ai/constructable-meta-share-image-1200x628px.jpg
json_schemas:
- name: PostGraphqlRequest
  property_count: 3
  slug: constructable-post-graphql-request
- name: PostOauthTokenRequest
  property_count: 6
  slug: constructable-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 5
  slug: constructable-post-oauth-token-response
jsonld:
- class_count: 3
  name: Constructable Context
  property_count: 14
  slug: constructable-context
layout: provider
modified: '2026-12-14'
name: Constructable
nav: Providers
network: true
overview: 'Constructable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Artificial Intelligence, Project Management, and Software-as-a-Service.


  The Constructable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Constructable''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: Constructable Plans Pricing
  plan_count: 4
  slug: constructable-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Constructable API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: constructable-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 33.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 34.7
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
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Constructable Authentication
  slug: constructable-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Constructable Domain Security
  slug: constructable-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: constructable
tags:
- Company
- Construction
- Artificial Intelligence
- Project Management
- Software-as-a-Service
website: https://www.constructable.ai/
---
