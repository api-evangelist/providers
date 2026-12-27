---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Karma.Domains Agentic Access
  operation_count: 40
  slug: karma-domains-agentic-access
  summary_line: 40 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.karma.domains
  baseurl_source: declared
  description: The domains API from Karma.Domains — 12 operation(s) for domains.
  name: Karma.Domains Domains API
  phrasing_intents:
  - id: check_domain_expiry_v1_domains_checker_expiry_get
    intent: Check if a domain is free to register
    question: Is this domain still available for registration right now?
  - id: get_domain_karma_metric_v1_domains_checker_karma_metric_get
    intent: Get a domain's Karma Metric
    question: What is the Karma Metric score for a domain?
  - id: domain_authority_checker_v1_domains_checker_domain_authority_get
    intent: Get live Domain Authority metrics
    question: What is the live Domain Authority for a domain?
  - id: domain_age_checker_v1_domains_checker_domain_age_get
    intent: Get a domain's Wayback archive age
    question: When was this domain first and last archived?
  - id: domain_expiry_checker_v1_domains_checker_registration_expiry_get
    intent: Get a domain's registration expiry
    question: When does this domain's registration actually expire?
  - id: backlink_checker_v1_domains_checker_backlinks_get
    intent: Get live backlink summary for a domain
    question: How many backlinks does this domain have?
  - id: anchor_text_checker_v1_domains_checker_anchors_get
    intent: Get anchor text for a domain's backlinks
    question: What anchor text do backlinks to this domain use?
  - id: website_page_counter_v1_domains_checker_pages_get
    intent: Count a site's sitemap pages
    question: How many unique pages does this website have?
  phrasing_ops: 12
  slug: karma-domains-domains-api
- baseURL: https://api.karma.domains
  baseurl_source: declared
  description: The reports API from Karma.Domains — 10 operation(s) for reports.
  name: Karma.Domains Reports API
  phrasing_intents:
  - id: search_bases_reports_v1_reports_search_post
    intent: Search expired, auction and backorder domains
    question: How do I find expired domains with a certain number of backlinks?
  - id: list_favorite_reports_v1_reports_favorites_get
    intent: List my favorite domain reports
    question: Which of my favorite reports are for expired domains?
  - id: add_favorite_report_v1_reports_favorites_post
    intent: Add a report to my favorites
    question: How do I save a domain report as a favorite?
  - id: remove_favorite_report_v1_reports_favorites_delete
    intent: Remove a report from my favorites
    question: How do I unfavorite a domain report I saved?
  - id: list_report_annotation_tags_v1_reports_annotations_tags_get
    intent: List my report annotation tags
    question: What annotation tags have I used on my reports?
  - id: get_report_annotation_v1_reports_annotations_get
    intent: Get a report's note and tags
    question: What note and tags exist for a particular domain report?
  - id: set_report_annotation_v1_reports_annotations_put
    intent: Set or clear a report's note and tags
    question: How do I add a note to a domain report?
  - id: delete_report_annotation_v1_reports_annotations_delete
    intent: Delete a report's annotation
    question: How do I remove the note and tags from a report?
  phrasing_ops: 14
  slug: karma-domains-reports-api
- baseURL: https://api.karma.domains
  baseurl_source: declared
  description: The user API from Karma.Domains — 3 operation(s) for user.
  name: Karma.Domains User API
  phrasing_intents:
  - id: list_user_saved_filters_v1_user_saved_filters_get
    intent: List my saved search filters
    question: Which saved filters have I set up for domain searches?
  - id: create_user_saved_filter_v1_user_saved_filters_post
    intent: Save a new search filter
    question: How do I save a domain search so I can run it again later?
  - id: get_user_saved_filter_v1_user_saved_filters__filter_id__get
    intent: Get one saved filter
    question: What filter settings does a particular saved filter use?
  - id: patch_user_saved_filter_v1_user_saved_filters__filter_id__patch
    intent: Update a saved filter
    question: Can I rename a saved filter or change its settings?
  - id: delete_user_saved_filter_v1_user_saved_filters__filter_id__delete
    intent: Delete a saved filter
    question: How do I remove a saved filter I no longer use?
  - id: get_current_user_profile_v1_user_get
    intent: Get my user profile and credits
    question: How many search credits do I have left?
  phrasing_ops: 6
  slug: karma-domains-user-api
- baseURL: https://api.karma.domains
  baseurl_source: declared
  description: The webhooks API from Karma.Domains — 5 operation(s) for webhooks.
  name: Karma.Domains Webhooks API
  phrasing_intents:
  - id: list_webhooks_v1_webhooks__get
    intent: List my webhook subscriptions
    question: Which webhooks have I subscribed to for domain reports?
  - id: create_webhook_v1_webhooks__post
    intent: Subscribe a webhook to domain events
    question: How do I get notified when a domain report starts matching my filter?
  - id: get_webhook_v1_webhooks__subscription_id__get
    intent: Get one webhook subscription
    question: What events and status does a specific webhook have?
  - id: patch_webhook_v1_webhooks__subscription_id__patch
    intent: Update a webhook subscription
    question: Can I pause a webhook without deleting it?
  - id: delete_webhook_v1_webhooks__subscription_id__delete
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving deliveries?
  - id: rotate_webhook_secret_v1_webhooks__subscription_id__secret_post
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: ping_webhook_v1_webhooks__subscription_id__ping_post
    intent: Send a test ping to a webhook
    question: Can I test that my webhook URL is receiving events?
  - id: webhook_deliveries_v1_webhooks__subscription_id__deliveries_get
    intent: List recent webhook deliveries
    question: Did my webhook receive recent deliveries?
  phrasing_ops: 8
  slug: karma-domains-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Karma Domains Webhooks
  slug: karma-domains-webhooks
common:
- group: other
  href: https://artifacts.apis.io/karma-domains/capabilities/karma-domains-capability-edges.yml
  title: Karma.Domains Business Capability Map
  type: CapabilityMap
  url: capabilities/karma-domains-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/karma-domains/plans/karma-domains-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/karma-domains-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/karma-domains/agentic-access/karma-domains-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/karma-domains-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/karma-domains/rules/karma-domains-rules.yml
  title: ''
  type: Spectral
  url: rules/karma-domains-rules.yml
- group: design
  href: https://artifacts.apis.io/karma-domains/json-ld/karma-domains-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/karma-domains-context.jsonld
- group: design
  href: https://artifacts.apis.io/karma-domains/vocabulary/karma-domains-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/karma-domains-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/karma-domains/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/karma-domains/asyncapi/karma-domains-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/karma-domains-webhooks.yml
- group: design
  href: https://artifacts.apis.io/karma-domains/data-model/karma-domains-data-model.yml
  title: ''
  type: DataModel
  url: data-model/karma-domains-data-model.yml
- group: build
  href: https://artifacts.apis.io/karma-domains/cli/karma-domains-cli.yml
  title: ''
  type: CLI
  url: cli/karma-domains-cli.yml
- group: design
  href: https://artifacts.apis.io/karma-domains/errors/karma-domains-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/karma-domains-problem-types.yml
- group: design
  href: https://artifacts.apis.io/karma-domains/conformance/karma-domains-conformance.yml
  title: ''
  type: Conformance
  url: conformance/karma-domains-conformance.yml
- group: agent
  href: https://artifacts.apis.io/karma-domains/llms/karma-domains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karma-domains-llms.txt
- group: agent
  href: https://artifacts.apis.io/karma-domains/well-known/karma-domains-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/karma-domains-well-known.yml
- group: other
  href: https://artifacts.apis.io/karma-domains/hosts/karma-domains-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karma-domains-hosts.yml
- group: other
  href: https://artifacts.apis.io/karma-domains/vendors/karma-domains-vendors.yml
  title: ''
  type: Vendors
  url: vendors/karma-domains-vendors.yml
- group: build
  href: https://artifacts.apis.io/karma-domains/packages/karma-domains-packages.yml
  title: ''
  type: SDKs
  url: packages/karma-domains-packages.yml
- group: build
  href: https://artifacts.apis.io/karma-domains/packages/karma-domains-packages.yml
  title: ''
  type: Packages
  url: packages/karma-domains-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://karma.domains/legal/terms.html
- group: operate
  title: ''
  type: Support
  url: https://karma.domains/en/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://karma.domains/legal/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://karma.domains/app/pricing/
- group: start
  title: ''
  type: Login
  url: https://karma.domains/app/auth/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/karma-domains
- group: docs
  title: ''
  type: Documentation
  url: https://api.karma.domains/docs
- group: company
  title: ''
  type: Blog
  url: https://karma.domains/en/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.karma.domains`
- group: docs
  title: ''
  type: APIReference
  url: https://karma.domains/en/expired-domains-api/
- group: auth
  href: https://artifacts.apis.io/karma-domains/authentication/karma-domains-authentication.yml
  title: ''
  type: Authentication
  url: authentication/karma-domains-authentication.yml
- group: auth
  href: https://artifacts.apis.io/karma-domains/security/karma-domains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karma-domains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://karma.domains
- group: commercial
  href: https://artifacts.apis.io/karma-domains/terms/karma-domains-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/karma-domains-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/karma-domains/privacy/karma-domains-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/karma-domains-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/karma-domains/eligibility/karma-domains-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/karma-domains-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/karma-domains/ai-preferences/karma-domains-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/karma-domains-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/karma-domains/data-license/karma-domains-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/karma-domains-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/karma-domains/expired-domains-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://karma.domains/.well-known/agent-skills/index.json
created: '2026-10-06'
description: Karma.Domains provides a public REST API delivering comprehensive domain intelligence for expired and auctioned domains. Leveraging data from over 40 auction sources and 90+ SEO filters, the API returns metrics such as Ahrefs DR, Majestic TF/CF, Moz DA, SEMrush scores, SimilarWeb traffic, Wayback history, backlink counts, domain age, and more. Users can query up to 400,000+ newly expired domains daily, apply advanced filters, save annotations, and receive enriched SEO data. The service offers a Pro tier with bearer token authentication, rate‑limited to 60 requests per minute, enabling integration into SEO tools, market analysis, and competitive research workflows.
finops:
- has_sources: true
  method: derived
  name: Karma.Domains Finops
  primary_unit: 99 credits
  service_category: ''
  slug: karma-domains-finops
  template: false
image: https://karma.domains/android-chrome-384x384.png
json_schemas:
- name: PublicUserProfileSchema
  property_count: 16
  slug: karma-domains-public-user-profile-schema
- name: ReportFullResponseSchema
  property_count: 25
  slug: karma-domains-report-full-response-schema
- name: ReportListFilterSchema
  property_count: 154
  slug: karma-domains-report-list-filter-schema
- name: WebhookSubscriptionResponse
  property_count: 15
  slug: karma-domains-webhook-subscription-response
- name: WebsitePageCounterResponseSchema
  property_count: 6
  slug: karma-domains-website-page-counter-response-schema
- name: WhoisLookupResultSchema
  property_count: 12
  slug: karma-domains-whois-lookup-result-schema
jsonld:
- class_count: 86
  name: Karma Domains Context
  property_count: 489
  slug: karma-domains-context
layout: provider
modified: '2026-10-06'
name: Karma.Domains
nav: Providers
network: true
overview: 'Karma.Domains publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Domains API, Reports API, User API, and 1 more. Tagged areas include Company, SEO, Domains, and Data.


  The Karma.Domains catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Karma.Domains'' developer surface includes CLI, support, pricing, documentation, engineering blog, API reference, authentication, and 31 more developer resources.'
plans:
- name: Karma.Domains Plans Pricing
  plan_count: 7
  slug: karma-domains-plans-pricing
- name: Karma.Domains Price Estimates
  plan_count: 0
  slug: karma-domains-price-estimates
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Karma.Domains API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: karma-domains-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.67
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 81.6
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Karma.Domains Authentication
  slug: karma-domains-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Karma.Domains Domain Security
  slug: karma-domains-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: karma-domains-manage-user-saved-filters
  slug: karma-domains-manage-user-saved-filters
  url: https://artifacts.apis.io/karma-domains/skills/karma-domains-manage-user-saved-filters.md
- name: karma-domains-reports-search-and-fetch
  slug: karma-domains-reports-search-and-fetch
  url: https://artifacts.apis.io/karma-domains/skills/karma-domains-reports-search-and-fetch.md
slug: karma-domains
tags:
- Company
- SEO
- Domains
- Data
website: https://karma.domains
---
