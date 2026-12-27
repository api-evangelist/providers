---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.arcade.software
  baseurl_source: declared
  description: 'Arcade API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Arcade API
  slug: arcade-software-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/arcade-software/plans/arcade-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcade-software-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arcade-software/rules/arcade-software-rules.yml
  title: ''
  type: Spectral
  url: rules/arcade-software-rules.yml
- group: design
  href: https://artifacts.apis.io/arcade-software/json-ld/arcade-software-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arcade-software-context.jsonld
- group: design
  href: https://artifacts.apis.io/arcade-software/vocabulary/arcade-software-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arcade-software-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arcade-software/data-model/arcade-software-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arcade-software-data-model.yml
- group: operate
  href: https://artifacts.apis.io/arcade-software/changelog/arcade-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/arcade-software-changelog.yml
- group: design
  href: https://artifacts.apis.io/arcade-software/conformance/arcade-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arcade-software-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arcade-software/llms/arcade-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcade-software-llms.txt
- group: auth
  href: https://artifacts.apis.io/arcade-software/well-known/arcade-software-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arcade-software-app-security.txt
- group: agent
  href: https://artifacts.apis.io/arcade-software/well-known/arcade-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arcade-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/arcade-software/hosts/arcade-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arcade-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/arcade-software/vendors/arcade-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arcade-software-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://arcadehq.statuspage.io
- group: auth
  title: ''
  type: Security
  url: https://www.arcade.software/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.arcade.software/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.arcade.software/post/wrike
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.arcade.software`
- group: auth
  href: https://artifacts.apis.io/arcade-software/security/arcade-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcade-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arcade.software/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcade.software/
- group: company
  title: ''
  type: Blog
  url: https://www.arcade.software/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.arcade.software/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arcade.software/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcade.software/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.arcade.software/contact-sales
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing common spec endpoints on api.arcade.software.
  evidence:
  - status: 404
    url: https://api.arcade.software/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Arcade is an AI-powered video generation platform designed for marketing teams. It enables users to create studio‑quality videos with brand‑consistent visuals, offering tools like talking‑head, how‑to tutorials, article‑to‑video conversion, and interactive demos. The service includes a Chrome extension for screen capture, a knowledge base, and integrations with popular AI tools, aiming to streamline content creation and boost engagement across channels.
image: https://cdn.prod.website-files.com/61d72a2cda50bc679e28766b/6ad6296fc947c3b5328c13c5_OG%402x.jpg
json_schemas:
- name: DeleteUsersResponse
  property_count: 2
  slug: arcade-software-delete-users-response
- name: GetTeamsResponse
  property_count: 7
  slug: arcade-software-get-teams-response
- name: PostArcadesRequest
  property_count: 4
  slug: arcade-software-post-arcades-request
- name: PostInsightsRequest
  property_count: 5
  slug: arcade-software-post-insights-request
- name: PostUsersRequest
  property_count: 3
  slug: arcade-software-post-users-request
- name: PostUsersResponse
  property_count: 2
  slug: arcade-software-post-users-response
jsonld:
- class_count: 10
  name: Arcade Software Context
  property_count: 20
  slug: arcade-software-context
layout: provider
modified: '2026-11-16'
name: Arcade
nav: Providers
network: true
overview: 'Arcade is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Marketing, Automation, and Platform.


  The Arcade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arcade''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: Arcade Plans Pricing
  plan_count: 4
  slug: arcade-software-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Arcade API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: arcade-software-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 41.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.39
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    conformance: first-party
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
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcade-software/arcade-software-2026-12-08T192731.png
security:
- kind: domain-security
  name: Arcade Domain Security
  slug: arcade-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arcade-software
tags:
- Artificial Intelligence
- Video
- Marketing
- Automation
- Platform
website: https://arcade.software/
---
