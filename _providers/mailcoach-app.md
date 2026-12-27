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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: paginated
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
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Mailcoach Agentic Access
  operation_count: 76
  slug: mailcoach-app-agentic-access
  summary_line: 76 operations · 47 acting
api_count: 1
apis:
- description: REST API for Laravel Mailcoach – send email campaigns, manage subscribers, and handle transactional mails.
  name: Mailcoach API
  slug: mailcoach-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Reusable emails sent from automation workflows
  name: Mailcoach Automation Mails API
  slug: mailcoach-app-automation-mails-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Automation workflows
  name: Mailcoach Automations API
  slug: mailcoach-app-automations-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Opens, clicks, unsubscribes, and bounces for a campaign
  name: Mailcoach Campaign Statistics API
  slug: mailcoach-app-campaign-statistics-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Email campaigns
  name: Mailcoach Campaigns API
  slug: mailcoach-app-campaigns-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Tracked links
  name: Mailcoach Links API
  slug: mailcoach-app-links-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Audience lists
  name: Mailcoach Lists API
  slug: mailcoach-app-lists-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Tag-based segments within a list
  name: Mailcoach Segments API
  slug: mailcoach-app-segments-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Individual sends (one per subscriber per campaign/automation mail)
  name: Mailcoach Sends API
  slug: mailcoach-app-sends-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Bulk subscriber imports
  name: Mailcoach Subscriber Imports API
  slug: mailcoach-app-subscriber-imports-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Subscribers of a list
  name: Mailcoach Subscribers API
  slug: mailcoach-app-subscribers-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Globally suppressed email addresses
  name: Mailcoach Suppressions API
  slug: mailcoach-app-suppressions-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Tags within a list
  name: Mailcoach Tags API
  slug: mailcoach-app-tags-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Reusable email templates
  name: Mailcoach Templates API
  slug: mailcoach-app-templates-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Transactional email templates and logged sends
  name: Mailcoach Transactional Mails API
  slug: mailcoach-app-transactional-mails-api
- baseURL: https://www.mailcoach.app/api
  baseurl_source: declared
  description: Images hosted by Mailcoach for use in email content
  name: Mailcoach Uploads API
  slug: mailcoach-app-uploads-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/mailcoach-app/capabilities/mailcoach-app-capability-edges.yml
  title: Mailcoach Business Capability Map
  type: CapabilityMap
  url: capabilities/mailcoach-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailcoach-app/agentic-access/mailcoach-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailcoach-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mailcoach-app/rate-limits/mailcoach-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailcoach-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailcoach-app/plans/mailcoach-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailcoach-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailcoach-app/rules/mailcoach-app-rules.yml
  title: ''
  type: Spectral
  url: rules/mailcoach-app-rules.yml
- group: design
  href: https://artifacts.apis.io/mailcoach-app/json-ld/mailcoach-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailcoach-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailcoach-app/vocabulary/mailcoach-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailcoach-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mailcoach-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mailcoach-app/data-model/mailcoach-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailcoach-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailcoach-app/errors/mailcoach-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailcoach-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailcoach-app/conformance/mailcoach-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailcoach-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailcoach-app/well-known/mailcoach-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailcoach-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailcoach-app/hosts/mailcoach-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailcoach-app-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.mailcoach.app/features/webhooks/
- group: operate
  title: ''
  type: Support
  url: https://www.mailcoach.app/support/
- group: auth
  title: ''
  type: Security
  url: https://www.mailcoach.app/security/
- group: build
  title: ''
  type: SDKs
  url: https://www.mailcoach.app/api-documentation/introduction/sdk/
- group: start
  title: ''
  type: Login
  url: https://dashboard.mailcoach.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.mailcoach.app/changelog/
- group: auth
  href: https://artifacts.apis.io/mailcoach-app/authentication/mailcoach-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailcoach-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailcoach-app/security/mailcoach-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailcoach-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mailcoach-app/security/mailcoach-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailcoach-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailcoach.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mailcoach.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.mailcoach.app/api-documentation/introduction/about-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailcoach.app/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.mailcoach.app/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mailcoach.app/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailcoach.app/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailcoach.app
created: '2026-11-17'
description: Mailcoach provides powerful email marketing tools for developers and businesses, offering features such as campaigns, automations, transactional emails, and a developer-friendly API. The platform emphasizes ease of use, GDPR compliance, and extensive documentation, catering to creators, startups, marketers, and EU businesses. It aims to help users build and grow audiences through flexible email solutions.
image: https://assets.mailcoach.app/social/social.png
jsonld:
- class_count: 37
  name: Mailcoach App Context
  property_count: 139
  slug: mailcoach-app-context
layout: provider
modified: '2026-11-17'
name: Mailcoach
nav: Providers
network: true
overview: 'Mailcoach publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Automation Mails API, Automations API, Campaign Statistics API, and 13 more. Tagged areas include Company, Email, Marketing, and GDPR.


  The Mailcoach catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mailcoach''s developer surface includes support, changelog, authentication, documentation, API reference, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Mailcoach Plans Pricing
  plan_count: 1
  slug: mailcoach-app-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Mailcoach Rate Limits
  slug: mailcoach-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Mailcoach API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 4
  slug: mailcoach-app-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.51
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.8
    catalog_earned_first_party: 20.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 57.6
    developer_ergonomics: 48.1
    discoverability: 67.9
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailcoach-app/mailcoach-app-2026-12-08T225755.png
security:
- kind: authentication
  name: Mailcoach Authentication
  slug: mailcoach-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mailcoach Domain Security
  slug: mailcoach-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mailcoach Vulnerability Disclosure
  slug: mailcoach-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: mailcoach-app
tags:
- Company
- Email
- Marketing
- GDPR
website: https://mailcoach.app/
---
