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
  score: 23.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Outbound webhooks from the One Click Contractor Estimator. Org admins configure an HTTPS endpoint and choose events (job, estimate, signed document, signable document and One Click Payments payment ev
  name: One Click Contractor Estimator Webhooks
  slug: one-click-contractor-webhooks
- description: 'The endpoints One Click Contractor documents for its invitation-only Zapier integration: token authentication and validation, sample-data triggers for estimates, jobs and organizations, and REST-hook '
  name: One Click Contractor Zapier API
  slug: one-click-contractor-zapier-api
artifact_total: 15
asyncapis:
- description: ''
  name: One Click Contractor Webhooks
  slug: one-click-contractor-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/one-click-contractor/llms/one-click-contractor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/one-click-contractor-llms.txt
- group: commercial
  href: https://artifacts.apis.io/one-click-contractor/plans/one-click-contractor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/one-click-contractor-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/one-click-contractor/rules/one-click-contractor-rules.yml
  title: ''
  type: Spectral
  url: rules/one-click-contractor-rules.yml
- group: design
  href: https://artifacts.apis.io/one-click-contractor/json-ld/one-click-contractor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/one-click-contractor-context.jsonld
- group: design
  href: https://artifacts.apis.io/one-click-contractor/vocabulary/one-click-contractor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/one-click-contractor-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/one-click-contractor/asyncapi/one-click-contractor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/one-click-contractor-webhooks.yml
- group: design
  href: https://artifacts.apis.io/one-click-contractor/data-model/one-click-contractor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/one-click-contractor-data-model.yml
- group: operate
  href: https://artifacts.apis.io/one-click-contractor/changelog/one-click-contractor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/one-click-contractor-changelog.yml
- group: design
  href: https://artifacts.apis.io/one-click-contractor/conventions/one-click-contractor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/one-click-contractor-conventions.yml
- group: auth
  href: https://artifacts.apis.io/one-click-contractor/authentication/one-click-contractor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/one-click-contractor-authentication.yml
- group: design
  href: https://artifacts.apis.io/one-click-contractor/lifecycle/one-click-contractor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/one-click-contractor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/one-click-contractor/conformance/one-click-contractor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/one-click-contractor-conformance.yml
- group: other
  href: https://artifacts.apis.io/one-click-contractor/hosts/one-click-contractor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/one-click-contractor-hosts.yml
- group: build
  href: https://artifacts.apis.io/one-click-contractor/integrations/one-click-contractor-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/one-click-contractor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/one-click-contractor/vendors/one-click-contractor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/one-click-contractor-vendors.yml
- group: auth
  href: https://artifacts.apis.io/one-click-contractor/security/one-click-contractor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-click-contractor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneclickcontractor.com
- group: docs
  title: ''
  type: Documentation
  url: https://occ.readme.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.oneclickcontractor.com/knowledge
- group: company
  title: ''
  type: Blog
  url: https://oneclickcontractor.com/blog
- group: start
  title: ''
  type: Login
  url: https://oneclickcontractor.com/login
- group: company
  title: ''
  type: Newsroom
  url: https://oneclickcontractor.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://oneclickcontractor.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneclickcontractor.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oneclickcontractor.com/terms-conditions
- group: build
  title: ''
  type: Integrations
  url: https://oneclickcontractor.com/partners
- group: operate
  title: ''
  type: ContactUs
  url: https://oneclickcontractor.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/one-click-contractor/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCyS4aI79Dcq4Zeq2-sXx0GA
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/oneclickcontractor/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oneclickcontractor.com/privacy-policy
created: '2026-12-23'
description: 'One Click Contractor (OCC) builds in-home sales software for home improvement contractors: One Click Estimating for quoting, branded proposals, e-signature and integrated One Click Payments, and 1LOOK Financing for multi-lender soft-pull customer financing, serving roofing, window replacement, one-day bath, exterior and interior remodeling companies. Its ReadMe developer documentation publishes Estimator webhooks (job, estimate, signed document, signable document and payment events delivered by HTTPS POST with optional Basic authentication), the Pattern document-template data reference, and the endpoints behind its invitation-only Zapier app.'
image: https://oneclickcontractor.com/hubfs/New%20Brand%20Assets/Website%20Updates%20Q3%202025/Window/window-estimating-software.webp
json_schemas:
- name: GetIntegrationsZapierEstimateSampleDataResponse
  property_count: 52
  slug: one-click-contractor-get-integrations-zapier-estimate-sample-data-response
- name: GetIntegrationsZapierJobSampleDataResponse
  property_count: 49
  slug: one-click-contractor-get-integrations-zapier-job-sample-data-response
- name: GetIntegrationsZapierOrgSampleDataResponse
  property_count: 61
  slug: one-click-contractor-get-integrations-zapier-org-sample-data-response
- name: PostIntegrationsZapierSubscribeRequest
  property_count: 5
  slug: one-click-contractor-post-integrations-zapier-subscribe-request
- name: PostIntegrationsZapierSubscribeResponse
  property_count: 5
  slug: one-click-contractor-post-integrations-zapier-subscribe-response
- name: PostIntegrationsZapierUnsubscribeRequest
  property_count: 5
  slug: one-click-contractor-post-integrations-zapier-unsubscribe-request
jsonld:
- class_count: 10
  name: One Click Contractor Context
  property_count: 157
  slug: one-click-contractor-context
layout: provider
modified: '2026-12-23'
name: One Click Contractor
nav: Providers
network: true
overview: 'One Click Contractor is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Zapier API, and 1 more. Tagged areas include Company, Construction, Home Improvement, Estimating, and Contractors.


  The One Click Contractor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  One Click Contractor''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, YouTube channel, and 25 more developer resources.'
plans:
- name: One Click Contractor Plans Pricing
  plan_count: 2
  slug: one-click-contractor-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: One Click Contractor Rate Limits
  slug: one-click-contractor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: One Click Contractor API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: one-click-contractor-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 36.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 21.4
  provenance:
    conformance: derived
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
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: One Click Contractor Authentication
  slug: one-click-contractor-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: One Click Contractor Domain Security
  slug: one-click-contractor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: one-click-contractor
tags:
- Company
- Construction
- Home Improvement
- Estimating
- Contractors
- Webhook
- Financing
- Proposals
website: https://oneclickcontractor.com
---
