---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
  score: 32.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for managing email campaigns, mailing lists, subscribers, templates, and analytics in Zoho Campaigns. Supports campaign creation, scheduling, sending, cloning, and reporting as well as contac
  name: Zoho Campaigns API
  slug: zoho-campaigns-api
- baseURL: https://campaigns.zoho.com/emailapi/v2/
  baseurl_source: declared
  description: Resource-oriented JSON REST API for sending email at volume from Zoho Campaigns. Covers transmissions (create, schedule, reschedule, cancel, fetch), stored HTML/text templates, recipient lists, the su
  name: Zoho Campaigns Email API
  slug: zoho-campaigns-email-api
artifact_total: 13
asyncapis:
- description: ''
  name: Zoho Campaigns Email Api Webhooks
  slug: zoho-campaigns-email-api-webhooks
common:
- group: other
  href: https://artifacts.apis.io/zoho-campaigns/capabilities/zoho-campaigns-capability-edges.yml
  title: Zoho Campaigns Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-campaigns-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/rules/zoho-campaigns-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-campaigns-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/json-ld/zoho-campaigns-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-campaigns-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/vocabulary/zoho-campaigns-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-campaigns-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/zoho-campaigns/hosts/zoho-campaigns-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-campaigns-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-campaigns/integrations/zoho-campaigns-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-campaigns-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-campaigns/vendors/zoho-campaigns-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-campaigns-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/campaigns/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/campaigns/help/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/campaigns/help/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.zoho.com/campaigns/help/developers/campaign-management.html
- group: start
  title: ''
  type: Quickstart
  url: https://www.zoho.com/campaigns/help/developers/access-token.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/community/zoho-campaigns
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/zoho-campaigns/
- group: other
  title: ''
  type: X
  url: https://x.com/zohocampaigns
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/campaigns/
- group: company
  href: https://artifacts.apis.io/zoho-campaigns/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/campaigns/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/campaigns/signup.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/campaigns/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.zoho.com/campaigns/whats-new.html
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/zoho-emailapi-b1/zoho-campaigns-email-api/collection/lhb7bxz/email-api-collection
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: auth
  title: ''
  type: Compliance
  url: https://www.zoho.com/compliance.html
- group: commercial
  href: https://artifacts.apis.io/zoho-campaigns/plans/zoho-campaigns-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-campaigns-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-campaigns/rate-limits/zoho-campaigns-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-campaigns-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-campaigns/finops/zoho-campaigns-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-campaigns-finops.yml
- group: auth
  href: https://artifacts.apis.io/zoho-campaigns/authentication/zoho-campaigns-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-campaigns-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-campaigns/scopes/zoho-campaigns-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-campaigns-scopes.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/errors/zoho-campaigns-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-campaigns-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/asyncapi/zoho-campaigns-email-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zoho-campaigns-email-api-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/conventions/zoho-campaigns-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-campaigns-conventions.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/lifecycle/zoho-campaigns-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-campaigns-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zoho-campaigns/changelog/zoho-campaigns-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zoho-campaigns-changelog.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/conformance/zoho-campaigns-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-campaigns-conformance.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/data-model/zoho-campaigns-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-campaigns-data-model.yml
- group: agent
  href: https://artifacts.apis.io/zoho-campaigns/llms/zoho-campaigns-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-campaigns-llms.txt
- group: agent
  href: https://artifacts.apis.io/zoho-campaigns/well-known/zoho-campaigns-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-campaigns-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zoho-campaigns/well-known/zoho-campaigns-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-campaigns-security.txt
- group: auth
  href: https://artifacts.apis.io/zoho-campaigns/security/zoho-campaigns-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-campaigns-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-campaigns/security/zoho-campaigns-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zoho-campaigns-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zoho-campaigns/security/zoho-campaigns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-campaigns-domain-security.yml
- group: design
  href: https://artifacts.apis.io/zoho-campaigns/json-ld/zoho-campaigns.json
  title: ''
  type: JSONLD
  url: json-ld/zoho-campaigns.json
- group: commercial
  href: https://artifacts.apis.io/zoho-campaigns/terms/zoho-campaigns-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zoho-campaigns-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zoho-campaigns/privacy/zoho-campaigns-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zoho-campaigns-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zoho-campaigns/compliance/zoho-campaigns-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zoho-campaigns-compliance.yml
- group: other
  href: https://artifacts.apis.io/zoho-campaigns/eligibility/zoho-campaigns-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zoho-campaigns-eligibility.yml
created: '2026-06-13'
description: Zoho Campaigns is Zoho Corporation's email marketing platform, and it exposes two distinct public API surfaces. The Zoho Campaigns API v1.1 is an RPC-over-HTTP interface for campaigns, mailing lists, contacts, segments, custom fields, merge tags, coupons, topics and automation workflows, authenticated with OAuth 2.0 against Zoho Accounts and returning JSON or XML selected with a resfmt query parameter. The Zoho Campaigns Email API v2 is a separate resource-oriented JSON REST API for transactional and bulk sending — transmissions, stored templates, recipient lists, suppression lists, sending and tracking domains, users, licensing, delivery reports and event webhooks — authenticated with an API key. Zoho publishes no OpenAPI for either surface; the machine-readable contract it does publish is a first-party Postman collection for the Email API.
finops:
- has_sources: true
  method: derived
  name: Zoho Campaigns Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-campaigns-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-campaigns.png
jsonld:
- class_count: 32
  name: Zoho Campaigns Context
  property_count: 82
  slug: zoho-campaigns-context
layout: provider
modified: '2026-08-13'
name: Zoho Campaigns
nav: Providers
network: true
overview: 'Zoho Campaigns is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Email API, and 1 more. Tagged areas include Email Marketing, Campaigns, Mailing Lists, Subscribers, and Email Templates.


  The Zoho Campaigns catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zoho Campaigns'' developer surface includes documentation, API reference, quickstart, support, engineering blog, pricing, signup flow, and 43 more developer resources.'
plans:
- name: Zoho Campaigns Plans Pricing
  plan_count: 3
  slug: zoho-campaigns-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Zoho Campaigns Rate Limits
  slug: zoho-campaigns-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Zoho Campaigns API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 6
  slug: zoho-campaigns-rules
scopes:
- name: Zoho Campaigns Scopes
  scope_count: 15
  slug: zoho-campaigns-scopes
  summary_line: 15 scopes · authorizationCode
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.58
      facet: regulatory
      mean: 20.4
      score: 44.3
      weight: 0.15
    base: 62.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.08
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 38.0
    developer_ergonomics: 58.1
    discoverability: 83.9
    operational_transparency: 83.3
  previous_composite: 66.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 44.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zoho-campaigns/zoho-campaigns-2026-06-20T201934.png
security:
- kind: authentication
  name: Zoho Campaigns Authentication
  slug: zoho-campaigns-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: Zoho Campaigns Domain Security
  slug: zoho-campaigns-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Campaigns Vulnerability Disclosure
  slug: zoho-campaigns-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Zoho Campaigns Trust Center
  slug: zoho-campaigns-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, ISO/IEC 20000-1, ISO 9001, ISO 22301, SOC 1 Type 2 (SSAE 18 / ISAE 3402), SOC 2 Type 2, SOC 2 + HIPAA Type 2, PCI DSS (SAQ-D), CSA STAR Self-Assessment, Cyber Essentials Plus, TX-RAMP, ENS (Esquema Nacional de Seguridad), NCA Class B (Saudi Arabia), NHS DSPT v8, GoBD, 21 CFR Part 11, EudraLex Annex 11, WCAG 2.2 AA
slug: zoho-campaigns
tags:
- Email Marketing
- Campaigns
- Mailing Lists
- Subscribers
- Email Templates
- A/B Testing
- Campaign Analytics
- Marketing Automation
- Transactional Email
- Webhook
website: https://www.zoho.com/campaigns/
---
