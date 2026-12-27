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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: WebEngage REST API for creating and updating users, tracking custom events, bulk user and event uploads, transactional and multi-campaign transaction sends, catalog uploads and custom recommendations.
  name: WebEngage REST API
  slug: webengage-rest-api
- baseURL: https://api.webengage.com
  baseurl_source: declared
  description: WebEngage API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: WebEngage API
  slug: webengage-api
artifact_total: 13
asyncapis:
- description: ''
  name: Webengage Webhooks
  slug: webengage-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/webengage/rate-limits/webengage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webengage-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/webengage/rules/webengage-rules.yml
  title: ''
  type: Spectral
  url: rules/webengage-rules.yml
- group: design
  href: https://artifacts.apis.io/webengage/json-ld/webengage-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/webengage-context.jsonld
- group: design
  href: https://artifacts.apis.io/webengage/vocabulary/webengage-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/webengage-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/webengage/asyncapi/webengage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/webengage-webhooks.yml
- group: design
  href: https://artifacts.apis.io/webengage/data-model/webengage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/webengage-data-model.yml
- group: operate
  href: https://artifacts.apis.io/webengage/changelog/webengage-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/webengage-changelog.yml
- group: design
  href: https://artifacts.apis.io/webengage/conventions/webengage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/webengage-conventions.yml
- group: design
  href: https://artifacts.apis.io/webengage/conventions/webengage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/webengage-conventions.yml
- group: auth
  href: https://artifacts.apis.io/webengage/authentication/webengage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webengage-authentication.yml
- group: operate
  href: https://artifacts.apis.io/webengage/lifecycle/webengage-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/webengage-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.webengage.com
- group: design
  href: https://artifacts.apis.io/webengage/lifecycle/webengage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/webengage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/webengage/errors/webengage-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/webengage-error-codes.yml
- group: design
  href: https://artifacts.apis.io/webengage/conformance/webengage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webengage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/webengage/llms/webengage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webengage-llms.txt
- group: agent
  href: https://artifacts.apis.io/webengage/well-known/webengage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webengage-well-known.yml
- group: other
  href: https://artifacts.apis.io/webengage/hosts/webengage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/webengage-hosts.yml
- group: build
  href: https://artifacts.apis.io/webengage/integrations/webengage-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/webengage-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/webengage/vendors/webengage-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/webengage-vendors.yml
- group: build
  href: https://artifacts.apis.io/webengage/packages/webengage-packages.yml
  title: ''
  type: SDKs
  url: packages/webengage-packages.yml
- group: build
  href: https://artifacts.apis.io/webengage/packages/webengage-packages.yml
  title: ''
  type: Packages
  url: packages/webengage-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://webengage.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://webengage.com/resource/newsroom/
- group: auth
  href: https://artifacts.apis.io/webengage/security/webengage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webengage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webengage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.webengage.com/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.webengage.com/docs/rest-api-getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledgebase.webengage.com/docs/preface
- group: company
  title: ''
  type: Blog
  url: https://webengage.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WebEngage
- group: start
  title: ''
  type: Login
  url: https://dashboard.webengage.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webengage.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webengage.com/legal/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://webengage.com/product-releases/
- group: build
  title: ''
  type: Integrations
  url: https://webengage.com/integrations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/webengage/
- group: other
  title: ''
  type: X
  url: https://x.com/WebEngage/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@webengage/
created: '2026-12-24'
description: WebEngage is a customer data and agentic marketing platform that unifies customer data and runs AI-powered, personalized journeys across channels including email, SMS, WhatsApp, RCS, mobile and web push, on-site messaging and digital advertising. Its suite covers a customer data platform, segmentation, analytics, journey automation, personalization and recommendations, with offices in Mumbai, Bengaluru, Gurgaon, São Paulo, Dubai and Jakarta. Developers integrate through Android, iOS, Web, React Native, Flutter and Cordova SDKs and REST APIs for tracking users and events, bulk user uploads, catalogs, transactional campaigns, surveys and GDPR requests.
image: https://webengage.com/wp-content/uploads/2026/09/Thumbnail-for-social-media-1.png
json_schemas:
- name: PostV1AccountsVa1W264DUsersRequest
  property_count: 3
  slug: webengage-post-v1-accounts-va1-w264-dusers-request
- name: PostV2AccountsLicensecodeTransactionRequest
  property_count: 14
  slug: webengage-post-v2-accounts-licensecode-transaction-request
- name: PostWebengageLogoPngRequest
  property_count: 3
  slug: webengage-post-webengage-logo-png-request
- name: Post236X236XidDc9A11Dc9Ae1696E7843D998F6F3E10A9125JpgRequest
  property_count: 3
  slug: webengage-post236-x236-xid-dc9-a11-dc9-ae1696-e7843-d998-f6-f3-e10-a9125-jpg-request
jsonld:
- class_count: 4
  name: Webengage Context
  property_count: 19
  slug: webengage-context
layout: provider
modified: '2026-12-24'
name: WebEngage
nav: Providers
network: true
overview: 'WebEngage is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Automation, Customer Data Platform, Customer Engagement, and Omnichannel Messaging.


  The WebEngage catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  WebEngage''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, YouTube channel, and 33 more developer resources.'
plans:
- name: WebEngage Plans Pricing
  plan_count: 0
  slug: webengage-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: WebEngage Rate Limits
  slug: webengage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: WebEngage API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: webengage-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 44.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.76
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 85.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: WebEngage Authentication
  slug: webengage-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: WebEngage Domain Security
  slug: webengage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: webengage
tags:
- Company
- Marketing Automation
- Customer Data Platform
- Customer Engagement
- Omnichannel Messaging
- Personalization
- Analytics
website: https://webengage.com/
---
