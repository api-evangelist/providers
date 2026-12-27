---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Google PageSpeed Agentic Access
  operation_count: 1
  slug: google-pagespeed-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://pagespeedonline.googleapis.com
  baseurl_source: declared
  description: The Pagespeed Pagespeedapi API from Google PageSpeed — 1 operation(s) for pagespeed pagespeedapi.
  name: Google PageSpeed Pagespeed Pagespeedapi API
  phrasing_intents:
  - id: pagespeedonline.pagespeedapi.runpagespeed
    intent: Run a PageSpeed analysis on a URL
    question: How fast is my page on mobile versus desktop?
  phrasing_ops: 1
  slug: google-pagespeed-pagespeedapi-api
artifact_total: 19
collections:
- collection_type: postman
  name: Google PageSpeed PageSpeed Insights Analysis API
  slug: postman-google-pagespeed-analysis-api
- collection_type: open
  name: Google PageSpeed PageSpeed Insights Analysis API
  slug: open-google-pagespeed-analysis-api
- collection_type: open
  name: Google PageSpeed PageSpeed Insights API
  slug: open-pagespeed-insights
common:
- group: design
  href: https://artifacts.apis.io/google-pagespeed/rules/google-pagespeed-rules.yml
  title: ''
  type: Spectral
  url: rules/google-pagespeed-rules.yml
- group: design
  href: https://artifacts.apis.io/google-pagespeed/rules/google-pagespeed-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-pagespeed-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-pagespeed/vocabulary/google-pagespeed-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-pagespeed-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-pagespeed/well-known/google-pagespeed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-pagespeed-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-pagespeed/hosts/google-pagespeed-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-pagespeed-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-pagespeed/integrations/google-pagespeed-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-pagespeed-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/google-pagespeed/overlays/google-pagespeed-analysis-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-pagespeed-analysis-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/google-pagespeed/finops/google-pagespeed-finops.yml
  title: ''
  type: FinOps
  url: finops/google-pagespeed-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-pagespeed/overview
- group: agent
  href: https://artifacts.apis.io/google-pagespeed/agentic-access/google-pagespeed-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-pagespeed-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-pagespeed/security/google-pagespeed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-pagespeed-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-pagespeed/authentication/google-pagespeed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-pagespeed-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pagespeed
- group: start
  title: ''
  type: Portal
  url: https://pagespeed.web.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/speed/docs/insights/v5/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/speed/docs/insights
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/speed/docs/insights/v5/get-started#APIKey
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/webmasters
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/apis/library/pagespeedonline.googleapis.com
- group: design
  href: https://artifacts.apis.io/google-pagespeed/json-ld/google-pagespeed-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-pagespeed-context.jsonld
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/speed/docs/insights/v5/reference
- group: start
  title: ''
  type: SignUp
  url: https://console.cloud.google.com/apis/credentials
- group: build
  href: https://artifacts.apis.io/google-pagespeed/packages/google-pagespeed-packages.yml
  title: ''
  type: Packages
  url: packages/google-pagespeed-packages.yml
- group: build
  href: https://artifacts.apis.io/google-pagespeed/packages/google-pagespeed-packages.yml
  title: ''
  type: SDKs
  url: packages/google-pagespeed-packages.yml
- group: auth
  href: https://artifacts.apis.io/google-pagespeed/well-known/google-pagespeed-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-pagespeed-security.txt
- group: auth
  href: https://artifacts.apis.io/google-pagespeed/security/google-pagespeed-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-pagespeed-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: design
  href: https://artifacts.apis.io/google-pagespeed/conformance/google-pagespeed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-pagespeed-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-pagespeed/errors/google-pagespeed-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-pagespeed-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-pagespeed/lifecycle/google-pagespeed-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-pagespeed-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/speed/docs/insights/release_notes
- group: operate
  href: https://artifacts.apis.io/google-pagespeed/changelog/google-pagespeed-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-pagespeed-changelog.yml
- group: auth
  href: https://artifacts.apis.io/google-pagespeed/scopes/google-pagespeed-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-pagespeed-scopes.yml
- group: start
  href: https://artifacts.apis.io/google-pagespeed/sandbox/google-pagespeed-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-pagespeed-sandbox.yml
- group: design
  href: https://artifacts.apis.io/google-pagespeed/conventions/google-pagespeed-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-pagespeed-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-pagespeed/data-model/google-pagespeed-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-pagespeed-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/google-pagespeed/plans/google-pagespeed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-pagespeed-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-pagespeed/rate-limits/google-pagespeed-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-pagespeed-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/google-pagespeed/rules/google-pagespeed-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-pagespeed-jsonschema-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/google-pagespeed/postman/google-pagespeed-analysis-api.postman_collection.json
  title: ''
  type: PostmanCollection
  url: postman/google-pagespeed-analysis-api.postman_collection.json
- group: commercial
  href: https://artifacts.apis.io/google-pagespeed/terms/google-pagespeed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-pagespeed-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/google-pagespeed/deprecation/google-pagespeed-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/google-pagespeed-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/google-pagespeed/eligibility/google-pagespeed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-pagespeed-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-pagespeed/data-license/google-pagespeed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-pagespeed-data-license.yml
created: '2026-03-13'
description: Google PageSpeed Insights provides APIs for analyzing the performance of web pages on both mobile and desktop devices, returning performance scores, Core Web Vitals metrics, and actionable optimization recommendations powered by Lighthouse.
finops:
- has_sources: true
  method: derived
  name: Google PageSpeed Finops
  primary_unit: ''
  service_category: ''
  slug: google-pagespeed-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-pagespeed.png
json_schemas:
- name: PagespeedApiPagespeedResponseV5
  property_count: 8
  slug: google-pagespeed-pagespeed-api-pagespeed-response-v5
- name: PageSpeed Insights Result
  property_count: 5
  slug: google-pagespeed-result
jsonld:
- class_count: 0
  name: Google Pagespeed Context
  property_count: 3
  slug: google-pagespeed-context
layout: provider
modified: '2026-08-13'
name: Google PageSpeed
nav: Providers
network: true
overview: 'Google PageSpeed is listed with 1 API on the [APIs.io](https://apis.io/) network: Pagespeed Pagespeedapi API. Tagged areas include Core Web Vitals, Google, Lighthouse, Page Speed, and SEO.


  The Google PageSpeed catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google PageSpeed''s developer surface includes authentication, developer portal, getting-started guide, documentation, support, developer console, API reference, and 41 more developer resources.'
plans:
- name: Google PageSpeed Plans Pricing
  plan_count: 0
  slug: google-pagespeed-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Google PageSpeed Rate Limits
  slug: google-pagespeed-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google PageSpeed — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-pagespeed-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Google PageSpeed API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: google-pagespeed-rules
scopes:
- name: Google PageSpeed Scopes
  scope_count: 1
  slug: google-pagespeed-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 53.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.45
  coverage:
    artifact_dirs: 46
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 60.0
    discoverability: 76.8
    operational_transparency: 54.8
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/google-pagespeed/google-pagespeed-2026-06-20T182219.png
security:
- kind: authentication
  name: Google PageSpeed Authentication
  slug: google-pagespeed-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google PageSpeed Domain Security
  slug: google-pagespeed-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Google PageSpeed Vulnerability Disclosure
  slug: google-pagespeed-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: audit-a-page-with-pagespeed-insights
  slug: google-pagespeed-audit-page-performance
  url: https://artifacts.apis.io/google-pagespeed/skills/google-pagespeed-audit-page-performance.md
- name: track-core-web-vitals-across-a-set-of-pages
  slug: google-pagespeed-track-core-web-vitals
  url: https://artifacts.apis.io/google-pagespeed/skills/google-pagespeed-track-core-web-vitals.md
slug: google-pagespeed
tags:
- Core Web Vitals
- Google
- Lighthouse
- Page Speed
- SEO
- Web Performance
website: https://www.google.com/
---
