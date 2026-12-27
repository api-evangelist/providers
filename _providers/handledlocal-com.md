---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    event_surface_described: verified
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
  score: 34.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Create, read, update and delete locations from your own systems, and query them for a custom front end.
  name: Handled Locator API
  slug: handled-locator-api
- baseURL: https://app.handledlocal.com
  baseurl_source: declared
  description: 'Handled API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Handled API
  slug: handledlocal-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Handledlocal Com Webhooks
  slug: handledlocal-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/handledlocal-com/plans/handledlocal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/handledlocal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/handledlocal-com/rules/handledlocal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/handledlocal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/handledlocal-com/json-ld/handledlocal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/handledlocal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/handledlocal-com/vocabulary/handledlocal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/handledlocal-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/handledlocal-com/asyncapi/handledlocal-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/handledlocal-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/handledlocal-com/data-model/handledlocal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/handledlocal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/handledlocal-com/conformance/handledlocal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/handledlocal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/handledlocal-com/llms/handledlocal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/handledlocal-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/handledlocal-com/well-known/handledlocal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/handledlocal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/handledlocal-com/hosts/handledlocal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/handledlocal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/handledlocal-com/vendors/handledlocal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/handledlocal-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://handledlocal.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://locator.handledlocal.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.handledlocal.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://locator.handledlocal.com/docs
- group: company
  title: ''
  type: Blog
  url: https://handledlocal.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://locator.handledlocal.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/handledlocal-com/security/handledlocal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/handledlocal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://handledlocal.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.handledlocal.com/api/mcp
  - status: 401
    url: https://locator.handledlocal.com/api/mcp
  - status: 200
    url: https://handledlocal.com/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Handled builds websites, software, and runs paid ads for local service businesses across the US, from its base in Houston, TX. The company ships its own SaaS product, ensuring the team building yours has done it before, and offers AI connectors for ChatGPT or Claude integration. Services include website design, SEO, paid ads management, AI automation, and ongoing site management, all tailored to local businesses.
image: https://handledlocal.com/og.png
json_schemas:
- name: GetApiV1LocationsResponse
  property_count: 1
  slug: handledlocal-com-get-api-v1-locations-response
- name: PatchApiV1LocationsIdRequest
  property_count: 1
  slug: handledlocal-com-patch-api-v1-locations-id-request
- name: PostApiV1LocationsRequest
  property_count: 5
  slug: handledlocal-com-post-api-v1-locations-request
- name: PostApiV1LocationsResponse
  property_count: 1
  slug: handledlocal-com-post-api-v1-locations-response
- name: PostHandledRequest
  property_count: 3
  slug: handledlocal-com-post-handled-request
jsonld:
- class_count: 5
  name: Handledlocal Com Context
  property_count: 10
  slug: handledlocal-com-context
layout: provider
modified: '2026-11-10'
name: Handled
nav: Providers
network: true
overview: 'Handled is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Web Development, Paid Advertising, and Local Business.


  The Handled catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Handled''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: Handled Plans Pricing
  plan_count: 4
  slug: handledlocal-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Handled API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: handledlocal-com-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 33.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 34.0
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
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/handledlocal-com/handledlocal-com-2026-12-08T213821.png
security:
- kind: domain-security
  name: Handled Domain Security
  slug: handledlocal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: handledlocal-com
tags:
- Company
- Software-as-a-Service
- Web Development
- Paid Advertising
- Local Business
website: https://handledlocal.com/
---
