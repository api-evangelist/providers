---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Icons
  name: Iconfinder
  slug: iconfinder
- baseURL: https://api.magnific.com
  baseurl_source: declared
  description: Iconfinder API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Iconfinder API
  slug: iconfinder-api
artifact_total: 13
asyncapis:
- description: ''
  name: Iconfinder Webhooks
  slug: iconfinder-webhooks
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.magnific.com/
- group: operate
  href: https://artifacts.apis.io/iconfinder/rate-limits/iconfinder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iconfinder-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/iconfinder/rules/iconfinder-rules.yml
  title: ''
  type: Spectral
  url: rules/iconfinder-rules.yml
- group: design
  href: https://artifacts.apis.io/iconfinder/json-ld/iconfinder-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iconfinder-context.jsonld
- group: design
  href: https://artifacts.apis.io/iconfinder/vocabulary/iconfinder-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iconfinder-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iconfinder/asyncapi/iconfinder-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/iconfinder-webhooks.yml
- group: design
  href: https://artifacts.apis.io/iconfinder/data-model/iconfinder-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iconfinder-data-model.yml
- group: operate
  href: https://artifacts.apis.io/iconfinder/changelog/iconfinder-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/iconfinder-changelog.yml
- group: auth
  href: https://artifacts.apis.io/iconfinder/authentication/iconfinder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iconfinder-authentication.yml
- group: design
  href: https://artifacts.apis.io/iconfinder/conformance/iconfinder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iconfinder-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iconfinder/llms/iconfinder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iconfinder-llms.txt
- group: other
  href: https://artifacts.apis.io/iconfinder/a2a/iconfinder-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/iconfinder-a2a.yml
- group: agent
  href: https://artifacts.apis.io/iconfinder/well-known/iconfinder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iconfinder-well-known.yml
- group: other
  href: https://artifacts.apis.io/iconfinder/hosts/iconfinder-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/iconfinder-hosts.yml
- group: build
  href: https://artifacts.apis.io/iconfinder/integrations/iconfinder-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/iconfinder-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/iconfinder/vendors/iconfinder-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/iconfinder-vendors.yml
- group: build
  href: https://artifacts.apis.io/iconfinder/packages/iconfinder-packages.yml
  title: ''
  type: SDKs
  url: packages/iconfinder-packages.yml
- group: build
  href: https://artifacts.apis.io/iconfinder/packages/iconfinder-packages.yml
  title: ''
  type: Packages
  url: packages/iconfinder-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magnific.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.magnific.com/hc/es
- group: start
  title: ''
  type: Sandbox
  url: https://www.magnific.com/api/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magnific.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.magnific.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.magnific.com/changelog/2026
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.magnific.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.magnific.com/introduction
- group: auth
  href: https://artifacts.apis.io/iconfinder/security/iconfinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iconfinder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.magnific.com
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Iconfinder provides a searchable library of over 2 million high-quality icons and illustrations, offering various formats and sizes for designers and developers. The API enables programmatic access to search, retrieve, and download icons, supporting filters such as categories, styles, and licensing. It is now hosted under the Magnific platform after a recent acquisition, with documentation available at docs.magnific.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iconfinder.png
json_schemas:
- name: GetV2CreditPricesResponse
  property_count: 5
  slug: iconfinder-get-v2-credit-prices-response
- name: PostV2FlowsFlowidRunResponse
  property_count: 2
  slug: iconfinder-post-v2-flows-flowid-run-response
- name: PostV2ImagesUpscaleRequest
  property_count: 3
  slug: iconfinder-post-v2-images-upscale-request
- name: PostV2VideosGenerateModelResponse
  property_count: 5
  slug: iconfinder-post-v2-videos-generate-model-response
- name: PostV2VideosMoveResponse
  property_count: 3
  slug: iconfinder-post-v2-videos-move-response
jsonld:
- class_count: 5
  name: Iconfinder Context
  property_count: 16
  slug: iconfinder-context
layout: provider
modified: '2026-05-28'
name: Iconfinder
nav: Providers
network: true
overview: 'Iconfinder is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Public APIs, Icons, Design, Search, and Downloads.


  The Iconfinder catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Iconfinder''s developer surface includes documentation, changelog, authentication, support, sandbox, pricing, getting-started guide, and 22 more developer resources.'
random_paper: 17
rate_limits:
- limit_count: 3
  name: Iconfinder Rate Limits
  slug: iconfinder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Iconfinder API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: iconfinder-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 39.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.5
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 36.4
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 48.8
    discoverability: 64.3
    operational_transparency: 50.0
  previous_composite: 4.1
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iconfinder/iconfinder-2026-06-20T183202.png
security:
- kind: authentication
  name: Iconfinder Authentication
  slug: iconfinder-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Iconfinder Domain Security
  slug: iconfinder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iconfinder
tags:
- Public APIs
- Icons
- Design
- Search
- Downloads
- Illustration
website: https://docs.magnific.com
---
