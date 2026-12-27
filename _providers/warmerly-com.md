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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Warmerly API provides endpoints for managing workspaces, projects, mailboxes, campaigns, and API keys. Documentation is available at the Warmerly Docs site.
  name: Warmerly API
  slug: warmerly-api
- baseURL: https://app.warmerly.com
  baseurl_source: declared
  description: Warmerly API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Warmerly API
  slug: warmerly-com-api
artifact_total: 16
asyncapis:
- description: ''
  name: Warmerly Com Webhooks
  slug: warmerly-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/warmerly-com/rate-limits/warmerly-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/warmerly-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/warmerly-com/plans/warmerly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warmerly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/warmerly-com/rules/warmerly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/warmerly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/warmerly-com/json-ld/warmerly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/warmerly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/warmerly-com/vocabulary/warmerly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/warmerly-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/warmerly-com/asyncapi/warmerly-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/warmerly-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/warmerly-com/data-model/warmerly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/warmerly-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/warmerly-com/changelog/warmerly-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/warmerly-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://warmerly.com/acceptable-use
- group: auth
  href: https://artifacts.apis.io/warmerly-com/authentication/warmerly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warmerly-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/warmerly-com/lifecycle/warmerly-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/warmerly-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/warmerly-com/lifecycle/warmerly-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/warmerly-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/warmerly-com/conformance/warmerly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/warmerly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/warmerly-com/llms/warmerly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warmerly-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/warmerly-com/well-known/warmerly-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/warmerly-com-security.txt
- group: auth
  href: https://artifacts.apis.io/warmerly-com/well-known/warmerly-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/warmerly-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/warmerly-com/well-known/warmerly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/warmerly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/warmerly-com/hosts/warmerly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/warmerly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/warmerly-com/vendors/warmerly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/warmerly-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://warmerly.com/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.warmerly.com
- group: start
  title: ''
  type: Login
  url: https://app.warmerly.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://warmerly.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://warmerly.com/docs/topics/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://warmerly.com/blog/cold-email-setup-guide
- group: auth
  href: https://artifacts.apis.io/warmerly-com/security/warmerly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/warmerly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/warmerly-com/security/warmerly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warmerly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://warmerly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://warmerly.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://warmerly.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.warmerly.com/
- group: operate
  title: ''
  type: Support
  url: https://warmerly.com/contact
- group: company
  title: ''
  type: Blog
  url: https://warmerly.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://warmerly.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://warmerly.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.warmerly.com/api/mcp
  - status: 401
    url: https://status.warmerly.com/api/mcp
  - status: 401
    url: https://docs.warmerly.com/api/mcp
  - status: 200
    url: https://warmerly.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Warmerly provides an email warm‑up service that helps users improve deliverability of cold‑outreach campaigns. By gradually increasing sending volume and monitoring SPF, DKIM, DMARC and blacklist status, the platform ensures new domains build a good reputation. It offers hosted mailboxes, free sandbox mailboxes, and tools such as SPF, DKIM, DMARC and blacklist checkers. Plans start at $19 per month with features for startups and agencies.
image: https://warmerly.com/api/og/generic?title=Email+warmup+that+lands+you+in+the+inbox&eyebrow=Warmerly&art=home
json_schemas:
- name: GetInboxContactsContactidTimelineResponse
  property_count: 5
  slug: warmerly-com-get-inbox-contacts-contactid-timeline-response
- name: GetKeysResponse
  property_count: 7
  slug: warmerly-com-get-keys-response
- name: GetLeadsTotalsResponse
  property_count: 4
  slug: warmerly-com-get-leads-totals-response
- name: PostInboxContactsContactidReplyRequest
  property_count: 4
  slug: warmerly-com-post-inbox-contacts-contactid-reply-request
- name: PostKeysResponse
  property_count: 4
  slug: warmerly-com-post-keys-response
- name: PostLeadsToCampaignRequest
  property_count: 4
  slug: warmerly-com-post-leads-to-campaign-request
jsonld:
- class_count: 39
  name: Warmerly Com Context
  property_count: 51
  slug: warmerly-com-context
layout: provider
modified: '2026-11-28'
name: Warmerly
nav: Providers
network: true
overview: 'Warmerly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email Warm-up, Cold Outreach, Deliverability, Software-as-a-Service, and Marketing.


  The Warmerly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Warmerly''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, pricing, support, and 28 more developer resources.'
plans:
- name: Warmerly Plans Pricing
  plan_count: 3
  slug: warmerly-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Warmerly Rate Limits
  slug: warmerly-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Warmerly API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 6
  slug: warmerly-com-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 54.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 81.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.9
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Warmerly Authentication
  slug: warmerly-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Warmerly Domain Security
  slug: warmerly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Warmerly Vulnerability Disclosure
  slug: warmerly-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: warmerly-com
tags:
- Email Warm-up
- Cold Outreach
- Deliverability
- Software-as-a-Service
- Marketing
website: https://warmerly.com/
---
