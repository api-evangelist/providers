---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Model Context Protocol (MCP) API for programmatic event management.
  name: Eventify MCP
  slug: eventify-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/eventify-io/security/eventify-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/eventify-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/eventify-io/llms/eventify-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eventify-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/eventify-io/well-known/eventify-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventify-io-security.txt
- group: auth
  href: https://artifacts.apis.io/eventify-io/well-known/eventify-io-hub-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventify-io-hub-security.txt
- group: auth
  href: https://artifacts.apis.io/eventify-io/well-known/eventify-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventify-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/eventify-io/well-known/eventify-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eventify-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/eventify-io/hosts/eventify-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eventify-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/eventify-io/vendors/eventify-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eventify-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eventify-io/security/eventify-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eventify-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eventify-io/security/eventify-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventify-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eventify.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.eventify.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hub.eventify.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://hub.eventify.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://eventify.io/request-demo
- group: operate
  title: ''
  type: Support
  url: https://eventify.io/knowledge-base
- group: company
  title: ''
  type: Blog
  url: https://eventify.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://eventify.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://eventify.io/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eventify.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eventify.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/eventify-io/terms/eventify-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventify-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventify-io/privacy/eventify-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eventify-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eventify-io/eligibility/eventify-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventify-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eventify-io/ai-preferences/eventify-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eventify-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eventify-io/data-license/eventify-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eventify-io-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://eventify.io/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: Documentation pages return HTML shells for typical OpenAPI paths, with no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://hub.eventify.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Eventify provides an all-in-one event management platform powered by AI agents, enabling in-person, virtual, and hybrid B2B events and conferences. It offers features such as registration, ticketing, event networking, attendee check‑in, badge printing, lead capture, mobile event app, event marketing tools, budgeting, speaker management, floor‑plan builder, agenda management, analytics, gamification, live polls, Q&A, community building, and AI‑driven insights, reducing costs and boosting sponsor attraction and attendee engagement.
image: https://cdn.prod.website-files.com/61cee5eb4d566d3471eca114/61d2ccc8ef42088439e7235a_Eventify%20Logo.svg
layout: provider
modified: '2026-11-07'
name: Eventify
nav: Providers
network: true
overview: 'Eventify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event Management, Artificial Intelligence, Software, Platform, and Conferences.


  Eventify''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 20 more developer resources.'
random_paper: 15
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 24.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.7
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Eventify Authentication
  slug: eventify-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Eventify Domain Security
  slug: eventify-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Eventify Vulnerability Disclosure
  slug: eventify-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eventify-io
tags:
- Event Management
- Artificial Intelligence
- Software
- Platform
- Conferences
- Hybrid Events
website: https://eventify.io/
---
