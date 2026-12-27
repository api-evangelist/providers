---
access_model:
  confidence: high
  label: Free · Self-serve signup, eligibility-gated
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Google Indexing Agentic Access
  operation_count: 2
  slug: google-indexing-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://indexing.googleapis.com
  baseurl_source: declared
  description: The UrlNotifications API from Google Indexing — 2 operation(s) for urlnotifications.
  name: Google Indexing URL Notifications API
  phrasing_intents:
  - id: indexing.urlNotifications.publish
    intent: Notify Google of a URL update or deletion
    question: How do I tell Google a page has been updated or deleted?
  - id: indexing.urlNotifications.getMetadata
    intent: Get indexing metadata for a URL
    question: Has Google seen my URL in an indexing notification?
  phrasing_ops: 2
  slug: google-indexing-urlnotifications-api
artifact_total: 25
collections:
- collection_type: postman
  name: Google Indexing urlNotifications API
  slug: postman-google-indexing-urlnotifications-api
- collection_type: postman
  name: Google Indexing urlNotifications urlNotifications:publish API
  slug: postman-google-indexing-urlnotifications-publish-api
- collection_type: open
  name: Google Indexing urlNotifications API
  slug: open-google-indexing-urlnotifications-api
- collection_type: open
  name: Google Indexing urlNotifications urlNotifications:publish API
  slug: open-google-indexing-urlnotifications-publish-api
- collection_type: open
  name: Google Indexing API
  slug: open-openapi
common:
- group: agent
  href: https://artifacts.apis.io/google-indexing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/rules/google-indexing-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-indexing-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/rules/google-indexing-rules.yml
  title: ''
  type: Spectral
  url: rules/google-indexing-rules.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/rules/google-indexing-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-indexing-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/json-ld/google-indexing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-indexing-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-indexing/vocabulary/google-indexing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-indexing-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/google-indexing/lifecycle/google-indexing-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/google-indexing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/errors/google-indexing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-indexing-problem-types.yml
- group: other
  href: https://artifacts.apis.io/google-indexing/hosts/google-indexing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-indexing-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-indexing/integrations/google-indexing-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-indexing-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/google-indexing/overlays/google-indexing-urlnotifications-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-indexing-urlnotifications-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-indexing/overlays/google-indexing-urlnotifications-publish-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-indexing-urlnotifications-publish-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-indexing/overview
- group: agent
  href: https://artifacts.apis.io/google-indexing/agentic-access/google-indexing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-indexing-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-indexing/security/google-indexing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-indexing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-indexing/security/google-indexing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-indexing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-indexing/authentication/google-indexing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-indexing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-indexing/scopes/google-indexing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-indexing-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/search/apis/indexing-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/search/apis/indexing-api/v3/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/search/apis/indexing-api
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/search/apis/indexing-api/v3/prereqs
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
  url: https://status.search.google.com/
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/webmasters/community
- group: design
  href: https://artifacts.apis.io/google-indexing/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/search/apis/indexing-api/v3/quota-pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.cloud.google.com/apis/library/indexing.googleapis.com
- group: company
  title: ''
  type: Blog
  url: https://developers.google.com/search/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  href: https://artifacts.apis.io/google-indexing/sandbox/google-indexing-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-indexing-sandbox.yml
- group: build
  href: https://artifacts.apis.io/google-indexing/packages/google-indexing-packages.yml
  title: ''
  type: Packages
  url: packages/google-indexing-packages.yml
- group: build
  href: https://artifacts.apis.io/google-indexing/packages/google-indexing-packages.yml
  title: ''
  type: SDKs
  url: packages/google-indexing-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-indexing/well-known/google-indexing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-indexing-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-indexing/well-known/google-indexing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-indexing-security.txt
- group: auth
  href: https://artifacts.apis.io/google-indexing/security/google-indexing-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/google-indexing-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/conformance/google-indexing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-indexing-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/errors/google-indexing-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-indexing-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/lifecycle/google-indexing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-indexing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/conventions/google-indexing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-indexing-conventions.yml
- group: operate
  href: https://artifacts.apis.io/google-indexing/changelog/google-indexing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-indexing-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/data-model/google-indexing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-indexing-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/google-indexing/plans/google-indexing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-indexing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-indexing/rate-limits/google-indexing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-indexing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-indexing/finops/google-indexing-finops.yml
  title: ''
  type: FinOps
  url: finops/google-indexing-finops.yml
- group: design
  href: https://artifacts.apis.io/google-indexing/rules/google-indexing-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-indexing-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/google-indexing/terms/google-indexing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-indexing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-indexing/privacy/google-indexing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-indexing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-indexing/eligibility/google-indexing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-indexing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-indexing/ai-preferences/google-indexing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-indexing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-indexing/data-license/google-indexing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-indexing-data-license.yml
created: '2026-03-13'
description: The Google Indexing API lets a site owner tell Google directly when a page has been added, updated, or removed, instead of waiting for a crawl. It is a two-operation API — publish a URL notification, and read back the latest notification metadata for a URL. Google restricts its use to pages carrying JobPosting structured data, or BroadcastEvent embedded in a VideoObject. It is free of charge, capped by default at 200 publish requests per day per Google Cloud project, and gated on Search Console ownership verification rather than on price.
finops:
- has_sources: true
  method: derived
  name: Google Indexing Finops
  primary_unit: ''
  service_category: ''
  slug: google-indexing-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-indexing.png
json_schemas:
- name: Google Indexing URL Notification
  property_count: 3
  slug: UrlNotification
- name: PublishUrlNotificationResponse
  property_count: 1
  slug: google-indexing-publish-url-notification-response
- name: UrlNotificationMetadata
  property_count: 3
  slug: google-indexing-url-notification-metadata
- name: UrlNotification
  property_count: 3
  slug: google-indexing-url-notification
jsonld:
- class_count: 13
  name: context Context
  property_count: 0
  slug: context
- class_count: 4
  name: Google Indexing Context
  property_count: 7
  slug: google-indexing-context
layout: provider
modified: '2026-08-13'
name: Google Indexing
nav: Providers
network: true
overview: 'Google Indexing publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: URL Notifications API. Tagged areas include Crawling, Google, Indexing, Search, and SEO.


  The Google Indexing catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Indexing''s developer surface includes authentication, developer portal, getting-started guide, documentation, support, API reference, pricing, and 47 more developer resources.'
plans:
- name: Google Indexing Plans Pricing
  plan_count: 1
  slug: google-indexing-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Google Indexing Rate Limits
  slug: google-indexing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Google Indexing — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: google-indexing-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Google Indexing API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: google-indexing-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Google Indexing API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 4
  slug: google-indexing-spectral-rules
scopes:
- name: Google Indexing Scopes
  scope_count: 1
  slug: google-indexing-scopes
  summary_line: 1 scope · jwt-bearer/authorizationCode
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.47
  coverage:
    artifact_dirs: 46
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 68.0
    discoverability: 66.1
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.5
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-indexing/google-indexing-2026-06-20T182255.png
security:
- kind: authentication
  name: Google Indexing Authentication
  slug: google-indexing-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Indexing Domain Security
  slug: google-indexing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Indexing Vulnerability Disclosure
  slug: google-indexing-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: tell-google-a-page-has-been-removed
  slug: google-indexing-remove-url-from-index
  url: https://artifacts.apis.io/google-indexing/skills/google-indexing-remove-url-from-index.md
- name: submit-a-url-to-google-for-crawling
  slug: google-indexing-submit-url-for-crawling
  url: https://artifacts.apis.io/google-indexing/skills/google-indexing-submit-url-for-crawling.md
slug: google-indexing
tags:
- Crawling
- Google
- Indexing
- Search
- SEO
- URLs
website: https://www.google.com/
---
