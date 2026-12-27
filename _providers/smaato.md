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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api-reporting.verve.com
  baseurl_source: declared
  description: 'Programmatic access to daily aggregated supply-side reporting metrics (impressions, payout, clicks, requests, fills and wins) for publishers on the Smaato / Verve Brand+ marketplace, with grouping by '
  name: Smaato (Verve Brand+) Publisher Reporting API
  slug: publisher-reporting-api
- baseURL: https://api-reporting.verve.com
  baseurl_source: declared
  description: Programmatic access to daily aggregated demand-side reporting metrics for DSPs and buyers on the Smaato / Verve Brand+ marketplace, with dimension grouping, filters, pagination and JSON or CSV export.
  name: Smaato (Verve Brand+) Demand Reporting API
  slug: demand-reporting-api
- baseURL: https://marketplace-api-external.verve.com
  baseurl_source: declared
  description: Lets buyers create, update, retrieve and list programmatic marketplace deals (PMP and preferred deals with targeting) on the Verve / Smaato marketplace, using OAuth 2.0 client-credentials tokens issue
  name: Verve Marketplace Deal API
  slug: marketplace-deal-api
- description: Real-time bidding integration for DSPs following the IAB OpenRTB 2.6 protocol, documenting which BidRequest, Source, Regs, DOOH and other objects and attributes the Smaato / Verve Brand+ exchange supp
  name: Smaato (Verve Brand+) OpenRTB 2.6 Integration
  slug: openrtb
artifact_total: 18
common:
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.smaato.com/privacy/
- group: operate
  href: https://artifacts.apis.io/smaato/rate-limits/smaato-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smaato-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/smaato/rules/smaato-rules.yml
  title: ''
  type: Spectral
  url: rules/smaato-rules.yml
- group: design
  href: https://artifacts.apis.io/smaato/json-ld/smaato-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smaato-context.jsonld
- group: design
  href: https://artifacts.apis.io/smaato/vocabulary/smaato-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smaato-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/smaato/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smaato/data-model/smaato-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smaato-data-model.yml
- group: operate
  href: https://artifacts.apis.io/smaato/changelog/smaato-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/smaato-changelog.yml
- group: design
  href: https://artifacts.apis.io/smaato/conventions/smaato-conventions.yml
  title: ''
  type: Conventions
  url: conventions/smaato-conventions.yml
- group: auth
  href: https://artifacts.apis.io/smaato/authentication/smaato-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smaato-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers-brand.verve.com/docs/brand-openrtb-specifications
- group: design
  href: https://artifacts.apis.io/smaato/lifecycle/smaato-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smaato-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smaato/errors/smaato-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smaato-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smaato/conformance/smaato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smaato-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smaato/llms/smaato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smaato-llms.txt
- group: other
  href: https://artifacts.apis.io/smaato/hosts/smaato-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smaato-hosts.yml
- group: build
  href: https://artifacts.apis.io/smaato/integrations/smaato-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/smaato-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smaato/vendors/smaato-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smaato-vendors.yml
- group: build
  href: https://artifacts.apis.io/smaato/packages/smaato-packages.yml
  title: ''
  type: SDKs
  url: packages/smaato-packages.yml
- group: build
  href: https://artifacts.apis.io/smaato/packages/smaato-packages.yml
  title: ''
  type: Packages
  url: packages/smaato-packages.yml
- group: auth
  href: https://artifacts.apis.io/smaato/security/smaato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smaato-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.smaato.com/publishers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.smaato.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers-brand.verve.com/docs/getting-started-with-brand
- group: docs
  title: ''
  type: APIReference
  url: https://developers-brand.verve.com/reference/publisher-reporting-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers-brand.verve.com/docs/getting-started-with-brand
- group: operate
  title: ''
  type: Support
  url: https://developers.smaato.com/support/
- group: start
  title: ''
  type: Login
  url: https://spx.smaato.com/
- group: start
  title: ''
  type: Login
  url: https://sdx.smaato.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers-brand.verve.com/docs/nextgen-sdk-android-changelog
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers-brand.verve.com/docs/ios-change-log
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smaato
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vervegroup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smaato.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smaato.com/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://www.smaato.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.smaato.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.smaato.com/press/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.smaato.com/publishers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Smaato is a mobile and omnichannel advertising technology platform, part of Verve Group, that runs the Smaato Publisher Platform (SPX) for app and web publishers and the Smaato Demand Platform (SDX) for DSPs and marketers, with NextGen SDKs for iOS and Android and an OpenRTB 2.6 programmatic marketplace. Smaato's marketplace is being folded into Verve Brand+ - smaato.com now redirects to verve.com and developers.smaato.com states its documentation is moving to developers-brand.verve.com, which publishes the Brand+ Publisher and Demand Reporting APIs and the Verve Marketplace Deal API (authenticated through auth.smaato.com).
image: https://www.smaato.com/wp-content/uploads/2025/04/spx-featured-image.png
json_schemas:
- name: GetBuyerDealsV1DealsIdResponse
  property_count: 6
  slug: smaato-get-buyer-deals-v1-deals-id-response
- name: GetBuyerDealsV1DealsResponse
  property_count: 4
  slug: smaato-get-buyer-deals-v1-deals-response
- name: PostBuyerDealsV1DealsRequest
  property_count: 8
  slug: smaato-post-buyer-deals-v1-deals-request
- name: PostBuyerDealsV1DealsResponse
  property_count: 6
  slug: smaato-post-buyer-deals-v1-deals-response
- name: PutBuyerDealsV1DealsIdRequest
  property_count: 5
  slug: smaato-put-buyer-deals-v1-deals-id-request
- name: PutBuyerDealsV1DealsIdResponse
  property_count: 6
  slug: smaato-put-buyer-deals-v1-deals-id-response
jsonld:
- class_count: 6
  name: Smaato Context
  property_count: 14
  slug: smaato-context
layout: provider
modified: '2026-12-24'
name: Smaato
nav: Providers
network: true
overview: 'Smaato is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including (Verve Brand+) Publisher Reporting API, (Verve Brand+) Demand Reporting API, Verve Marketplace Deal API, and 1 more. Tagged areas include Company, Advertising, AdTech, Mobile Advertising, and Programmatic.


  The Smaato catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Smaato''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 31 more developer resources.'
plans:
- name: Smaato Plans Pricing
  plan_count: 0
  slug: smaato-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: Smaato Rate Limits
  slug: smaato-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Smaato API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: smaato-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 43.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 54.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Smaato Authentication
  slug: smaato-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Smaato Domain Security
  slug: smaato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: smaato-manage-marketplace-deal
  slug: smaato-manage-marketplace-deal
  url: https://artifacts.apis.io/smaato/skills/smaato-manage-marketplace-deal.md
- name: smaato-pull-daily-reporting
  slug: smaato-pull-daily-reporting
  url: https://artifacts.apis.io/smaato/skills/smaato-pull-daily-reporting.md
slug: smaato
tags:
- Company
- Advertising
- AdTech
- Mobile Advertising
- Programmatic
- OpenRTB
- Reporting
- SDK
website: https://www.smaato.com/publishers/
---
