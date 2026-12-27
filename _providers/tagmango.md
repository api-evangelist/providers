---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api-prod-new.tagmango.com
  baseurl_source: declared
  description: RESTful API giving partners and outside developers access to TagMango's core platform functions - accounts, analytics, automation, broadcasts, courses, certificates, community, feed, cloud, consultati
  name: TagMango External API
  slug: tagmango-external-api
- baseURL: https://api-prod-new.tagmango.com
  baseurl_source: declared
  description: Dedicated APIs for platform integrations and migrations - add a customer to a mango (migrate user), revoke a user's access, and register or delete webhook subscriptions for order, course, subscription
  name: TagMango Integration APIs and Webhooks
  slug: tagmango-integration-api
artifact_total: 19
asyncapis:
- description: ''
  name: Tagmango Webhooks
  slug: tagmango-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.tagmango.com/
- group: operate
  href: https://artifacts.apis.io/tagmango/rate-limits/tagmango-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tagmango-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tagmango/plans/tagmango-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tagmango-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tagmango/rules/tagmango-rules.yml
  title: ''
  type: Spectral
  url: rules/tagmango-rules.yml
- group: design
  href: https://artifacts.apis.io/tagmango/json-ld/tagmango-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tagmango-context.jsonld
- group: design
  href: https://artifacts.apis.io/tagmango/vocabulary/tagmango-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tagmango-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tagmango/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tagmango/asyncapi/tagmango-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tagmango-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tagmango/data-model/tagmango-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tagmango-data-model.yml
- group: design
  href: https://artifacts.apis.io/tagmango/conventions/tagmango-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tagmango-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tagmango/security/tagmango-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tagmango-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tagmango/authentication/tagmango-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tagmango-authentication.yml
- group: operate
  href: https://artifacts.apis.io/tagmango/lifecycle/tagmango-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tagmango-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tagmango/lifecycle/tagmango-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tagmango-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tagmango/errors/tagmango-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tagmango-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tagmango/conformance/tagmango-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tagmango-conformance.yml
- group: other
  href: https://artifacts.apis.io/tagmango/overlays/tagmango-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tagmango-openapi-generated-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tagmango/well-known/tagmango-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tagmango-www-security.txt
- group: auth
  href: https://artifacts.apis.io/tagmango/well-known/tagmango-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tagmango-security.txt
- group: auth
  href: https://artifacts.apis.io/tagmango/well-known/tagmango-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tagmango-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/tagmango/well-known/tagmango-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tagmango-well-known.yml
- group: other
  href: https://artifacts.apis.io/tagmango/hosts/tagmango-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tagmango-hosts.yml
- group: build
  href: https://artifacts.apis.io/tagmango/integrations/tagmango-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tagmango-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tagmango/vendors/tagmango-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tagmango-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tagmango/security/tagmango-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tagmango-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tagmango/security/tagmango-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tagmango-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tagmango.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tagmango.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tagmango.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tagmango.com/docs/api-reference
- group: commercial
  title: ''
  type: Pricing
  url: https://tagmango.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.tagmango.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.tagmango.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TagMango
- group: start
  title: ''
  type: Login
  url: https://tagmango.com/web/login
- group: start
  title: ''
  type: SignUp
  url: https://tagmango.com/web/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tagmango.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tagmango.com/privacy
created: '2026-12-23'
description: TagMango is an all-in-one platform for coaches and creators, backed by Y Combinator, that lets them run courses, communities, live workshops and webinars, payments, gamification, broadcasts and landing pages under their own whitelabel host. Its developer surface is a RESTful external API (Bearer API key plus an x-whitelabel-host header) available to coaches on the Ultimate plan, a set of Integration APIs for user migration and revocation, and a webhook system for order, course, subscription, webinar and account events.
image: https://tagmango.com/favicon.ico
json_schemas:
- name: DeleteApiV1ExternalWorkshopsVideoCallsGroups66C4964C11E7Fef2
  property_count: 14
  slug: tagmango-delete-api-v1-external-workshops-video-calls-groups66-c4964-c11-e7-fef2
- name: DeleteApiV1ExternalWorkshopsVideoCalls66C4964C11E7Fef26751F3
  property_count: 41
  slug: tagmango-delete-api-v1-external-workshops-video-calls66-c4964-c11-e7-fef26751-f3
- name: GetApiV1ExternalFeedsPostsResponse
  property_count: 16
  slug: tagmango-get-api-v1-external-feeds-posts-response
- name: GetApiV1ExternalSubscriptions62F1F378A7Aeb6Ce86Fae3DdRespons
  property_count: 20
  slug: tagmango-get-api-v1-external-subscriptions62-f1-f378-a7-aeb6-ce86-fae3-dd-respons
- name: GetApiV1ExternalWorkshopsVideoCallsGroups66C4964C11E7Fef2675
  property_count: 14
  slug: tagmango-get-api-v1-external-workshops-video-calls-groups66-c4964-c11-e7-fef2675
- name: PostApiV1ExternalTransactionsResponse
  property_count: 17
  slug: tagmango-post-api-v1-external-transactions-response
jsonld:
- class_count: 120
  name: Tagmango Context
  property_count: 61
  slug: tagmango-context
layout: provider
modified: '2026-12-24'
name: TagMango
nav: Providers
network: true
overview: 'TagMango is listed with 2 APIs on the [APIs.io](https://apis.io/) network: External API and Integration APIs and Webhooks. Tagged areas include Company, Creator Economy, Courses, Community, and Coaching.


  The TagMango catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TagMango''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: TagMango Plans Pricing
  plan_count: 4
  slug: tagmango-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: TagMango Rate Limits
  slug: tagmango-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: TagMango API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 7
  slug: tagmango-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 19.5
      score: 31.7
      weight: 0.15
    base: 46.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.99
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 45.9
    discoverability: 66.1
    operational_transparency: 47.6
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TagMango Authentication
  slug: tagmango-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: TagMango Domain Security
  slug: tagmango-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TagMango Vulnerability Disclosure
  slug: tagmango-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: tagmango-grant-and-revoke-subscription
  slug: tagmango-grant-and-revoke-subscription
  url: https://artifacts.apis.io/tagmango/skills/tagmango-grant-and-revoke-subscription.md
- name: tagmango-manage-webhook
  slug: tagmango-manage-webhook
  url: https://artifacts.apis.io/tagmango/skills/tagmango-manage-webhook.md
- name: tagmango-migrate-and-revoke-customer
  slug: tagmango-migrate-and-revoke-customer
  url: https://artifacts.apis.io/tagmango/skills/tagmango-migrate-and-revoke-customer.md
slug: tagmango
tags:
- Company
- Creator Economy
- Courses
- Community
- Coaching
- Webhook
- Payments
website: https://tagmango.com/
---
