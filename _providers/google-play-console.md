---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Google Play Console Developer Reporting Agentic Access
  operation_count: 25
  slug: google-play-console-agentic-access
  summary_line: 25 operations
api_count: 3
apis:
- baseURL: https://playdeveloperreporting.googleapis.com
  baseurl_source: declared
  description: The Play Console Anomalies API from Google Play Console Developer Reporting — 1 operation(s) for play console anomalies.
  name: Google Play Console Developer Reporting Play Console Anomalies API
  slug: google-play-console-anomalies-api
- baseURL: https://playdeveloperreporting.googleapis.com
  baseurl_source: declared
  description: The Play Console Apps API from Google Play Console Developer Reporting — 2 operation(s) for play console apps.
  name: Google Play Console Developer Reporting Play Console Apps API
  slug: google-play-console-apps-api
- baseURL: https://playdeveloperreporting.googleapis.com
  baseurl_source: declared
  description: The Play Console Vitals API from Google Play Console Developer Reporting — 22 operation(s) for play console vitals.
  name: Google Play Console Developer Reporting Play Console Vitals API
  slug: google-play-console-vitals-api
artifact_total: 17
collections:
- collection_type: postman
  name: Google Play Console Developer Reporting Google Play Developer Reporting V1alpha1 API
  slug: postman-google-play-console-v1alpha1-api
- collection_type: open
  name: Google Play Console Developer Reporting Google Play Developer Reporting V1alpha1 API
  slug: open-google-play-console-v1alpha1-api
- collection_type: open
  name: Google Play Console Developer Reporting Google Play Developer Reporting API
  slug: open-openapi
common:
- group: other
  href: https://artifacts.apis.io/google-play-console/capabilities/google-play-console-capability-edges.yml
  title: Google Play Console Developer Reporting Business Capability Map
  type: CapabilityMap
  url: capabilities/google-play-console-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google-play-console/llms/google-play-console-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-play-console-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1580488676:1794453672152587
- group: design
  href: https://artifacts.apis.io/google-play-console/rules/google-play-console-rules.yml
  title: ''
  type: Spectral
  url: rules/google-play-console-rules.yml
- group: design
  href: https://artifacts.apis.io/google-play-console/rules/google-play-console-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-play-console-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-play-console/json-ld/google-play-console-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-play-console-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-play-console/vocabulary/google-play-console-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-play-console-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-play-console/data-model/google-play-console-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-play-console-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-play-console/errors/google-play-console-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-play-console-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-play-console/conformance/google-play-console-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-play-console-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-play-console/well-known/google-play-console-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-play-console-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-play-console/hosts/google-play-console-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-play-console-hosts.yml
- group: operate
  href: https://artifacts.apis.io/google-play-console/rate-limits/google-play-console-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-play-console-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-play-console/finops/google-play-console-finops.yml
  title: ''
  type: FinOps
  url: finops/google-play-console-finops.yml
- group: company
  title: ''
  type: Website
  url: https://play.google.com/console/about/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-play-console-developer-reporting/overview
- group: agent
  href: https://artifacts.apis.io/google-play-console/agentic-access/google-play-console-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-play-console-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-play-console/security/google-play-console-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-play-console-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-play-console/security/google-play-console-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-play-console-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-play-console/authentication/google-play-console-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-play-console-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-play-console/scopes/google-play-console-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-play-console-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://play.google.com/console
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/play/developer/reporting/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/play/developer/reporting
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/play/developer/reporting/overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://play.google.com/about/developer-distribution-agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-play-console/json-ld/json-ld.yml
  title: ''
  type: JSONLD
  url: json-ld/json-ld.yml
- group: commercial
  href: https://artifacts.apis.io/google-play-console/terms/google-play-console-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-play-console-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-play-console/privacy/google-play-console-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-play-console-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-play-console/eligibility/google-play-console-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-play-console-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-play-console/data-license/google-play-console-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-play-console-data-license.yml
created: '2026-03-13'
description: The Google Play Developer Reporting API provides programmatic access to Play Console data for app performance metrics, error reports, and quality insights. It enables developers to build automated workflows and integrate Play Console analytics into internal business reporting and analysis systems.
finops:
- has_sources: false
  method: generated
  name: Google Play Console Developer Reporting Finops
  primary_unit: request
  service_category: API
  slug: google-play-console-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-play-console.png
jsonld:
- class_count: 57
  name: Google Play Console Context
  property_count: 79
  slug: google-play-console-context
layout: provider
modified: '2026-05-19'
name: Google Play Console Developer Reporting
nav: Providers
network: true
overview: 'Google Play Console Developer Reporting is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Play Console Anomalies API, Play Console Apps API, and Play Console Vitals API. Tagged areas include Analytics, Android, Application, Google Play Console, and Quality.


  The Google Play Console Developer Reporting catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Play Console Developer Reporting''s developer surface includes authentication, developer portal, getting-started guide, documentation, and 30 more developer resources.'
plans:
- name: Google Play Console Developer Reporting Plans Pricing
  plan_count: 0
  slug: google-play-console-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Google Play Console Developer Reporting Rate Limits
  slug: google-play-console-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Play Console Developer Reporting — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-play-console-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Play Console Developer Reporting API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: google-play-console-rules
scopes:
- name: Google Play Console Developer Reporting Scopes
  scope_count: 1
  slug: google-play-console-scopes
  summary_line: 1 scope · authorizationCode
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
    base: 53.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.36
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.2
    catalog_earned_first_party: 8.0
    catalog_gap: 44.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 46.0
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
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
screenshot: https://apis.io/screenshots/google-play-console/google-play-console-2026-06-20T182226.png
security:
- kind: authentication
  name: Google Play Console Developer Reporting Authentication
  slug: google-play-console-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Play Console Developer Reporting Domain Security
  slug: google-play-console-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Play Console Developer Reporting Vulnerability Disclosure
  slug: google-play-console-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-play-console
tags:
- Analytics
- Android
- Application
- Google Play Console
- Quality
- Reporting
website: https://play.google.com/console/about/
---
