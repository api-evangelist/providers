---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: API documentation for JooVoice, providing AI-driven phone call capabilities.
  name: JooVoice API
  slug: api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/joovoice-com/changelog/joovoice-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/joovoice-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/joovoice-com/security/joovoice-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/joovoice-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/joovoice-com/authentication/joovoice-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/joovoice-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/joovoice-com/llms/joovoice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/joovoice-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/joovoice-com/well-known/joovoice-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joovoice-com-security.txt
- group: auth
  href: https://artifacts.apis.io/joovoice-com/well-known/joovoice-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/joovoice-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/joovoice-com/well-known/joovoice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joovoice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/joovoice-com/hosts/joovoice-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/joovoice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/joovoice-com/vendors/joovoice-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/joovoice-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.joovoice.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.joovoice.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://joovoice.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://joovoice.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joovoice.com/
- group: auth
  href: https://artifacts.apis.io/joovoice-com/security/joovoice-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/joovoice-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/joovoice-com/security/joovoice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joovoice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joovoice.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.joovoice.com/mcp
  - status: 200
    url: https://joovoice.com/
  reason: partner-login
  state: gated
created: '2026-11-13'
description: JooVoice provides AI-driven phone call capabilities, allowing agents to make real-world calls across 67 countries. Users can automate tasks like appointment scheduling, refunds, or personal messages via voice AI. The platform emphasizes privacy, with calls recorded only for quality, not used to train models, and offers pay‑per‑call pricing with no subscription. It integrates with popular agents such as Grok Bot, Claude, and Muse, and offers an MCP server for easy connection.
image: https://joovoice.com/og/home.jpg?v=4
layout: provider
modified: '2026-11-13'
name: JooVoice
nav: Providers
network: true
overview: 'JooVoice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice, Phone Calls, and Automation.


  JooVoice''s developer surface includes changelog, authentication, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    base: 20.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 21.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joovoice-com/joovoice-com-2026-12-08T222206.png
security:
- kind: authentication
  name: JooVoice Authentication
  slug: joovoice-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JooVoice Domain Security
  slug: joovoice-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: JooVoice Vulnerability Disclosure
  slug: joovoice-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: joovoice-com
tags:
- Company
- Artificial Intelligence
- Voice
- Phone Calls
- Automation
- Privacy
website: https://joovoice.com/
---
