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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- baseURL: https://api.trustcomponent.com/taxvalidation/v1
  baseurl_source: declared
  description: Trust VAT Checker API validates EU VAT IDs against official registries with audit-proof evidence, returning validation results for single and batch checks, with webhooks for completed validations. Con
  name: Trust VAT Checker API
  slug: vat-checker-api
- description: TrustCaptcha API lets a backend validate the result of the TrustCaptcha invisible, EU-hosted bot-protection widget, verifying a captcha solution server-side before accepting a form submission or reque
  name: TrustCaptcha API
  slug: trustcaptcha-api
- baseURL: https://api.trustcomponent.com/monitoring
  baseurl_source: declared
  description: 'TrustComponent Monitoring (TrustMonitoring) API receives heartbeat pings from scheduled jobs and services and lets alerts be acknowledged, as part of EU-hosted website and uptime monitoring. Contract '
  name: TrustComponent Monitoring API
  slug: trustmonitoring-api
- baseURL: https://api.trustcomponent.com/analytics
  baseurl_source: declared
  description: TrustAnalytics API ingests server-side analytics events and returns privacy-friendly website statistics such as overviews, timeseries, breakdowns, conversions and realtime visitors. Contract generated
  name: TrustAnalytics API
  slug: trustanalytics-api
artifact_total: 16
asyncapis:
- description: ''
  name: Trustcomponent Com Webhooks
  slug: trustcomponent-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/trustcomponent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/trustcomponent-com/changelog/trustcomponent-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trustcomponent-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/trustcomponent-com/authentication/trustcomponent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustcomponent-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trustcomponent-com/rules/trustcomponent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trustcomponent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trustcomponent-com/json-ld/trustcomponent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trustcomponent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trustcomponent-com/vocabulary/trustcomponent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustcomponent-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trustcomponent-com/asyncapi/trustcomponent-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trustcomponent-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trustcomponent-com/data-model/trustcomponent-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustcomponent-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/trustcomponent-com/conformance/trustcomponent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustcomponent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustcomponent-com/llms/trustcomponent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustcomponent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trustcomponent-com/well-known/trustcomponent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustcomponent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustcomponent-com/hosts/trustcomponent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustcomponent-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trustcomponent.com/
- group: start
  title: ''
  type: SignUp
  url: https://id.trustcomponent.com/signup?product=vatchecker&cta=get-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trustcomponent
- group: auth
  href: https://artifacts.apis.io/trustcomponent-com/security/trustcomponent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustcomponent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustcomponent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trustcomponent.com/api/tax-validation/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trustcomponent.com/en/products/vat-checker/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.trustcomponent.com/en/contact?product=vat-checker
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustcomponent.com/en/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustcomponent.com/en/legal/privacy-policy
coverage:
  checked: '2026-12-06'
  detail: Provider’s documentation pages are HTML without an OpenAPI/AsyncAPI/GraphQL spec
  evidence:
  - status: 200
    url: https://docs.trustcomponent.com/api/analytics/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: TrustComponent (Trustcaptcha GmbH) provides a suite of EU‑hosted web infrastructure services, including the invisible TrustCaptcha bot‑protection widget, TrustMonitoring uptime and heartbeat monitoring, TrustAnalytics privacy‑friendly web analytics, and the Trust VAT Checker for audit‑proof EU VAT ID validation. All services expose REST APIs hosted on api.trustcomponent.com and are documented at docs.trustcomponent.com, offering European businesses secure, compliant, and data‑sovereign solutions.
json_schemas:
- name: GetAnalyticsV1WebsitesCc2E2D5ED1Ef4A7FA7BdDec5B37Df47AStatsB
  property_count: 5
  slug: trustcomponent-com-get-analytics-v1-websites-cc2-e2-d5-ed1-ef4-a7-fa7-bd-dec5-b37-df47-astats-b
- name: GetTaxvalidationV1ValidationResultsValidationresultidRespons
  property_count: 11
  slug: trustcomponent-com-get-taxvalidation-v1-validation-results-validationresultid-respons
- name: GetWebsitesIdStatsBreakdownsResponse
  property_count: 5
  slug: trustcomponent-com-get-websites-id-stats-breakdowns-response
- name: GetWebsitesIdStatsOverviewResponse
  property_count: 6
  slug: trustcomponent-com-get-websites-id-stats-overview-response
- name: GetWebsitesIdStatsTimeseriesResponse
  property_count: 5
  slug: trustcomponent-com-get-websites-id-stats-timeseries-response
- name: PostTaxvalidationV1ValidationsResponse
  property_count: 10
  slug: trustcomponent-com-post-taxvalidation-v1-validations-response
jsonld:
- class_count: 10
  name: Trustcomponent Com Context
  property_count: 32
  slug: trustcomponent-com-context
layout: provider
modified: '2026-12-06'
name: TrustComponent
nav: Providers
network: true
overview: 'TrustComponent is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Trust VAT Checker API, Monitoring API, TrustAnalytics API, and 1 more. Tagged areas include Company, VAT, Validation, EU, and CAPTCHA.


  The TrustComponent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TrustComponent''s developer surface includes changelog, authentication, signup flow, documentation, pricing, support, and 16 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: TrustComponent API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: trustcomponent-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 36.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TrustComponent Authentication
  slug: trustcomponent-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TrustComponent Domain Security
  slug: trustcomponent-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: trustcomponent-com-taxvalidation-process
  slug: trustcomponent-com-taxvalidation-process
  url: https://artifacts.apis.io/trustcomponent-com/skills/trustcomponent-com-taxvalidation-process.md
slug: trustcomponent-com
tags:
- Company
- VAT
- Validation
- EU
- CAPTCHA
- Monitoring
- Analytics
website: https://www.trustcomponent.com/
---
