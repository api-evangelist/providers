---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 2
  name: Bondery Agentic Access
  operation_count: 119
  slug: usebondery-com-agentic-access
  summary_line: 119 operations · 68 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Public authentication metadata. `GET /oauth-providers` reports which sign-in providers are configured on this API process (GitHub, LinkedIn, email/magic-link — booleans only). Social sign-in and accou
  name: Bondery Auth API
  slug: usebondery-com-auth-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: AI chat assistant
  name: Bondery Chat API
  slug: usebondery-com-chat-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Contact management operations
  name: Bondery Contacts API
  slug: usebondery-com-contacts-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Browser extension integration endpoints
  name: Bondery Extension API
  slug: usebondery-com-extension-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Address autocomplete and geocoding proxy
  name: Bondery Geocode API
  slug: usebondery-com-geocode-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Group management operations
  name: Bondery Groups API
  slug: usebondery-com-groups-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Liveness and readiness probes. `GET /health/live` returns 200 when the process is running (no dependency checks). `GET /health/ready` probes Postgres, object storage, Redis, and integration config; ca
  name: Bondery Health API
  slug: usebondery-com-health-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Contact import from social platforms
  name: Bondery Import API
  slug: usebondery-com-import-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Interaction timeline events
  name: Bondery Interactions API
  slug: usebondery-com-interactions-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Authenticated user profile, settings, and feedback
  name: Bondery Me API
  slug: usebondery-com-me-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Public mobile app configuration. `GET /mobile/manifest` advertises the current production CalVer for a non-blocking update check. Not a health probe — use `GET /health/live` for liveness.
  name: Bondery Mobile API
  slug: usebondery-com-mobile-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Share contacts via email
  name: Bondery Share API
  slug: usebondery-com-share-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Subscription and billing management
  name: Bondery Subscriptions API
  slug: usebondery-com-subscriptions-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Mobile offline sync — bootstrap, pull, and push
  name: Bondery Sync API
  slug: usebondery-com-sync-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Tag management operations
  name: Bondery Tags API
  slug: usebondery-com-tags-api
- baseURL: https://api.usebondery.test
  baseurl_source: declared
  description: Inbound webhooks from third-party services
  name: Bondery Webhooks API
  slug: usebondery-com-webhooks-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/usebondery-com/capabilities/usebondery-com-capability-edges.yml
  title: Bondery Business Capability Map
  type: CapabilityMap
  url: capabilities/usebondery-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usebondery-com/agentic-access/usebondery-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usebondery-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usebondery-com/plans/usebondery-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usebondery-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usebondery-com/rules/usebondery-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usebondery-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usebondery-com/json-ld/usebondery-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usebondery-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usebondery-com/vocabulary/usebondery-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usebondery-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usebondery-com/data-model/usebondery-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usebondery-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/usebondery-com/changelog/usebondery-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/usebondery-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/usebondery-com/conventions/usebondery-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/usebondery-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/usebondery-com/conventions/usebondery-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/usebondery-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/usebondery-com/authentication/usebondery-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usebondery-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/usebondery-com/errors/usebondery-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usebondery-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usebondery-com/conformance/usebondery-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usebondery-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usebondery-com/llms/usebondery-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usebondery-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/usebondery-com/well-known/usebondery-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usebondery-com-security.txt
- group: auth
  href: https://artifacts.apis.io/usebondery-com/well-known/usebondery-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usebondery-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/usebondery-com/well-known/usebondery-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usebondery-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usebondery-com/hosts/usebondery-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usebondery-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usebondery.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://usebondery.com/status
- group: auth
  title: ''
  type: Security
  url: https://usebondery.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://usebondery.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usebondery.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.usebondery.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://usebondery.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://usebondery.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://usebondery.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://usebondery.com/docs/api/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://usebondery.com/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.usebondery.com`
- group: auth
  href: https://artifacts.apis.io/usebondery-com/security/usebondery-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usebondery-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usebondery-com/security/usebondery-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usebondery-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usebondery.com/
created: '2026-11-27'
description: Bondery is an open-source personal relationship manager (PRM) that helps users track relationships, remember details, and stay connected with their network. It provides tools for managing contacts, notes, reminders, and communication history, aiming to improve personal and professional bonding through a simple web interface.
image: https://usebondery.com/opengraph-image
json_schemas:
- name: Contact
  property_count: 32
  slug: usebondery-com-contact
- name: DeleteContactsResponse
  property_count: 2
  slug: usebondery-com-delete-contacts-response
- name: Group
  property_count: 7
  slug: usebondery-com-group
- name: Interaction
  property_count: 9
  slug: usebondery-com-interaction
- name: PaginationMeta
  property_count: 6
  slug: usebondery-com-pagination-meta
- name: Tag
  property_count: 6
  slug: usebondery-com-tag
jsonld:
- class_count: 10
  name: Usebondery Com Context
  property_count: 56
  slug: usebondery-com-context
layout: provider
modified: '2026-11-27'
name: Bondery
nav: Providers
network: true
overview: 'Bondery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Auth API, Chat API, Contacts API, and 13 more. Tagged areas include Company, Open Source, Personal CRM, Relationship Management, and Productivity.


  The Bondery catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bondery''s developer surface includes changelog, authentication, documentation, engineering blog, API reference, getting-started guide, and 27 more developer resources.'
plans:
- name: Bondery Plans Pricing
  plan_count: 2
  slug: usebondery-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Bondery API Rules
  rule_count: 73
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 18
  slug: usebondery-com-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 74.4
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Bondery Authentication
  slug: usebondery-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Bondery Domain Security
  slug: usebondery-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bondery Vulnerability Disclosure
  slug: usebondery-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usebondery-com
tags:
- Company
- Open Source
- Personal CRM
- Relationship Management
- Productivity
website: https://usebondery.com/
---
