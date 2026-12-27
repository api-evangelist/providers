---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: RESTful Email API providing endpoints for sending emails, managing domains, contacts, campaigns, webhooks and more.
  name: Emailit API
  slug: emailit-api
- baseURL: https://api.emailit.com/v2
  baseurl_source: declared
  description: Emailit API reference API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Emailit API reference API
  slug: api-reference-api
- baseURL: https://api.emailit.com/v2
  baseurl_source: declared
  description: Emailit core API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Emailit core API
  slug: core-api
- baseURL: https://api.emailit.com/v2
  baseurl_source: declared
  description: 'Emailit Inbox Alpha Hosted mailboxes on your domain: webmail, mail apps, calendars and c API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the p'
  name: 'Emailit Inbox Alpha Hosted mailboxes on your domain: webmail, mail apps, calendars and c API'
  slug: inbox-api
artifact_total: 12
asyncapis:
- description: ''
  name: Emailit Com Webhooks
  slug: emailit-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/emailit-com/plans/emailit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emailit-com/rules/emailit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/emailit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/emailit-com/json-ld/emailit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/emailit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/emailit-com/vocabulary/emailit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emailit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emailit-com/asyncapi/emailit-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emailit-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/emailit-com/data-model/emailit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/emailit-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/emailit-com/changelog/emailit-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emailit-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/emailit-com/conventions/emailit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emailit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/emailit-com/authentication/emailit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emailit-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/emailit-com/conformance/emailit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emailit-com/llms/emailit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/emailit-com/well-known/emailit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emailit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/emailit-com/hosts/emailit-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/emailit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emailit-com/vendors/emailit-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/emailit-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://emailit.com/products/webhooks/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.emailit.com
- group: auth
  title: ''
  type: Security
  url: https://emailit.com/products/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://emailit.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emailit
- group: operate
  title: ''
  type: ChangeLog
  url: https://emailit.com/docs/changelog/
- group: company
  title: ''
  type: Blog
  url: https://emailit.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://emailit.com/docs/quickstart/api
- group: auth
  href: https://artifacts.apis.io/emailit-com/security/emailit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emailit.com
- group: docs
  title: ''
  type: Documentation
  url: https://emailit.com/docs/api-reference/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emailit.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emailit.com/privacy-policy/
coverage:
  checked: '2026-12-20'
  detail: API reference page provides HTML documentation but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://emailit.com/docs/api-reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Emailit provides a comprehensive email sending platform offering a RESTful Email API, SMTP relay, inbound email processing, webhooks, and marketing tools. It enables developers to send transactional and bulk emails, manage domains, track deliveries, and integrate AI-powered content generation. The service includes detailed analytics, deliverability monitoring, and compliance features such as GDPR and DMARC reporting, all hosted on EU infrastructure.
image: https://emailit.com/og-image.png
json_schemas:
- name: PostV2EmailsRequest
  property_count: 4
  slug: emailit-com-post-v2-emails-request
- name: PostV2InboxRequest
  property_count: 2
  slug: emailit-com-post-v2-inbox-request
jsonld:
- class_count: 2
  name: Emailit Com Context
  property_count: 6
  slug: emailit-com-context
layout: provider
modified: '2026-12-19'
name: Emailit
nav: Providers
network: true
overview: 'Emailit is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including API reference API, core API, Inbox Alpha Hosted mailboxes on your domain: webmail, mail apps, calendars and c API, and 1 more. Tagged areas include Email, Email Service, SMTP, and Marketing.


  The Emailit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Emailit''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Emailit Plans Pricing
  plan_count: 4
  slug: emailit-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Emailit API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: emailit-com-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 41.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.1
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 26.5
    developer_ergonomics: 34.9
    discoverability: 69.6
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Emailit Authentication
  slug: emailit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Emailit Domain Security
  slug: emailit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emailit-com
tags:
- Email
- Email Service
- SMTP
- Marketing
website: https://emailit.com
---
