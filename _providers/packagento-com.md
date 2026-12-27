---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Packagento provides Composer repository endpoints for Magento 2 modules, including package listings and authentication via project tokens.
  name: Packagento API
  slug: packagento-api
- description: 'Packagento API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Packagento API
  slug: packagento-com-api
artifact_total: 10
asyncapis:
- description: ''
  name: Packagento Com Webhooks
  slug: packagento-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/packagento-com/capabilities/packagento-com-capability-edges.yml
  title: Packagento Business Capability Map
  type: CapabilityMap
  url: capabilities/packagento-com-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://packagento.com/docs/pricing/
- group: design
  href: https://artifacts.apis.io/packagento-com/rules/packagento-com-rules.yml
  title: ''
  type: Spectral
  url: rules/packagento-com-rules.yml
- group: design
  href: https://artifacts.apis.io/packagento-com/json-ld/packagento-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/packagento-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/packagento-com/vocabulary/packagento-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/packagento-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/packagento-com/asyncapi/packagento-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/packagento-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/packagento-com/data-model/packagento-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/packagento-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/packagento-com/changelog/packagento-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/packagento-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/packagento-com/authentication/packagento-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/packagento-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/packagento-com/conformance/packagento-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/packagento-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/packagento-com/llms/packagento-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/packagento-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/packagento-com/well-known/packagento-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/packagento-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/packagento-com/hosts/packagento-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/packagento-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/packagento-com/vendors/packagento-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/packagento-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://packagento.com/customer/account/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://packagento.com/docs/composer-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Packagento
- group: auth
  href: https://artifacts.apis.io/packagento-com/security/packagento-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packagento-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packagento.com/
- group: docs
  title: ''
  type: Documentation
  url: https://packagento.com/docs/composer-setup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packagento.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packagento.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://packagento.com/contact/
created: '2026-11-20'
description: Packagento is a Composer registry for Magento 2 modules, offering a marketplace where developers can buy, sell, and install extensions. It provides a hosted MCP server enabling AI agents to discover, license, and install modules with per‑project tokens, license‑aware updates, and integration via Composer. The platform lists verified vendors, supports AI‑ready module discovery, and includes tools for managing packages and licensing.
json_schemas:
- name: PostComposerDownloadsRequest
  property_count: 1
  slug: packagento-com-post-composer-downloads-request
- name: PostRestV1AngeoProductFeedsFeedA1B2C3ProductsUpsertRequest
  property_count: 2
  slug: packagento-com-post-rest-v1-angeo-product-feeds-feed-a1-b2-c3-products-upsert-request
- name: PostRestV1AngeoProductFeedsRequest
  property_count: 2
  slug: packagento-com-post-rest-v1-angeo-product-feeds-request
jsonld:
- class_count: 3
  name: Packagento Com Context
  property_count: 5
  slug: packagento-com-context
layout: provider
modified: '2026-11-20'
name: Packagento
nav: Providers
network: true
overview: 'Packagento is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Magento, Composer, PHP, and E-Commerce.


  The Packagento catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Packagento''s developer surface includes pricing, changelog, authentication, getting-started guide, documentation, support, and 17 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Packagento API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: packagento-com-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 28.4
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Packagento Authentication
  slug: packagento-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Packagento Domain Security
  slug: packagento-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: packagento-com
tags:
- Marketplace
- Magento
- Composer
- PHP
- E-Commerce
website: https://packagento.com/
---
