---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Spryker provides a composable eCommerce platform with APIs documented in their developer portal, but no public machine‑readable contract was found.
  name: Spryker API
  slug: spryker-api
- baseURL: http://glue-backend.eu.spryker.local
  baseurl_source: declared
  description: Spryker integrations API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Spryker integrations API
  slug: integrations-api
- baseURL: http://glue-backend.eu.spryker.local
  baseurl_source: declared
  description: Spryker pbc API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Spryker pbc API
  slug: pbc-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/spryker/rules/spryker-rules.yml
  title: ''
  type: Spectral
  url: rules/spryker-rules.yml
- group: design
  href: https://artifacts.apis.io/spryker/json-ld/spryker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spryker-context.jsonld
- group: design
  href: https://artifacts.apis.io/spryker/vocabulary/spryker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spryker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spryker/data-model/spryker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spryker-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spryker/changelog/spryker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spryker-changelog.yml
- group: design
  href: https://artifacts.apis.io/spryker/conventions/spryker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spryker-conventions.yml
- group: design
  href: https://artifacts.apis.io/spryker/conformance/spryker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spryker-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spryker/llms/spryker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spryker-llms.txt
- group: other
  href: https://artifacts.apis.io/spryker/hosts/spryker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spryker-hosts.yml
- group: other
  href: https://artifacts.apis.io/spryker/vendors/spryker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spryker-vendors.yml
- group: build
  href: https://artifacts.apis.io/spryker/packages/spryker-packages.yml
  title: ''
  type: SDKs
  url: packages/spryker-packages.yml
- group: build
  href: https://artifacts.apis.io/spryker/packages/spryker-packages.yml
  title: ''
  type: Packages
  url: packages/spryker-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://spryker.com/about-us/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spryker
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spryker.com/docs/dg/dev/development-getting-started-guide
- group: auth
  href: https://artifacts.apis.io/spryker/security/spryker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spryker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spryker.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spryker.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.spryker.com
- group: company
  title: ''
  type: Blog
  url: https://spryker.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.spryker.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spryker.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spryker.com/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.spryker.com/spryker-privacy-notice-applicants
- group: company
  title: ''
  type: Newsroom
  url: https://spryker.com/news
coverage:
  checked: '2026-12-18'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was discovered.
  evidence:
  - status: 200
    url: https://docs.spryker.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Spryker is a leading composable B2B eCommerce platform enabling enterprises to build, scale, and customize digital commerce solutions. It offers modular architecture, headless capabilities, AI-driven commerce, and extensive integration options for ERP, CRM, and payment systems. Spryker serves industries such as automotive, industrial manufacturing, high‑tech, life sciences, and wholesale, providing a flexible foundation for marketplaces, self‑service portals, and enterprise storefronts.
json_schemas:
- name: GetDiscountsResponse
  property_count: 3
  slug: spryker-get-discounts-response
- name: PostDiscountsRequest
  property_count: 11
  slug: spryker-post-discounts-request
- name: PostGlossaryKeysRequest
  property_count: 4
  slug: spryker-post-glossary-keys-request
- name: PostGlossaryKeysResponse
  property_count: 6
  slug: spryker-post-glossary-keys-response
- name: PostPushNotificationProvidersRequest
  property_count: 12
  slug: spryker-post-push-notification-providers-request
- name: PostPushNotificationProvidersResponse
  property_count: 10
  slug: spryker-post-push-notification-providers-response
jsonld:
- class_count: 11
  name: Spryker Context
  property_count: 34
  slug: spryker-context
layout: provider
modified: '2026-12-17'
name: Spryker
nav: Providers
network: true
overview: 'Spryker is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including integrations API, pbc API, and 1 more. Tagged areas include B2B, E-Commerce, Composable, Platform, and Enterprise.


  The Spryker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spryker''s developer surface includes changelog, getting-started guide, documentation, engineering blog, support, and 20 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Spryker API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 3
  slug: spryker-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 34.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.88
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 27.7
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spryker Domain Security
  slug: spryker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spryker
tags:
- B2B
- E-Commerce
- Composable
- Platform
- Enterprise
website: https://spryker.com
---
