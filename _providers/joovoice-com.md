---
access_model:
  confidence: high
  gated: none
  gated_source: []
  label: Prepaid calls with no subscription. Connect with OAuth or an agent key.
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://joovoice.com/api
  - https://joovoice.com/apis.json
  - https://joovoice.com/instructions.md
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that lets an AI agent prepare an outbound phone call, review the price, approve it, follow its progress and read the result. Streamable HTTP and JSON-RPC 2.0, with OAuth sign-in or a
  name: JooVoice API
  slug: api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/joovoice-com/rate-limits/joovoice-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/joovoice-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/joovoice-com/plans/joovoice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/joovoice-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/joovoice-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/joovoice-com/conventions/joovoice-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/joovoice-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/joovoice-com/conventions/joovoice-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/joovoice-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/joovoice-com/scopes/joovoice-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/joovoice-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/joovoice-com/errors/joovoice-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/joovoice-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/joovoice-com/conformance/joovoice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/joovoice-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/joovoice-com/integrations/joovoice-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/joovoice-com-integration-edges.yml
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
  type: X-Hosts
  url: hosts/joovoice-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/joovoice-com/vendors/joovoice-com-vendors.yml
  title: ''
  type: X-Vendors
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
- group: docs
  title: ''
  type: Documentation
  url: https://joovoice.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://joovoice.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://joovoice.com/api#pricing
- group: operate
  title: ''
  type: Support
  url: https://app.joovoice.com/support
- group: start
  title: ''
  type: SignUp
  url: https://app.joovoice.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JooCorp
- group: company
  title: ''
  type: Blog
  url: https://joovoice.com/articles
- group: build
  title: ''
  type: Integrations
  url: https://joovoice.com/docs
- group: other
  title: ''
  type: AITransparency
  url: https://joovoice.com/api#security
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://app.joovoice.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.joovoice.com/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://app.joovoice.com/terms-of-service
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joovoice.com/
created: '2026-11-13'
description: 'JooVoice is an outbound AI phone-calling service that lets a person''s AI agent make real phone calls to businesses and people in 68 countries and territories: reservations, appointments, cancellations, refunds and enquiries. Agents connect to its hosted remote MCP server with OAuth or an owner-created agent key, prepare a call, show the price, and read back the outcome, transcript and recording. A Standard call costs US$1.50 (1 credit) including the first five minutes, with no subscription. JooVoice says it is an AI and that the call is recorded. Per its privacy policy it never clones voices, makes voiceprints or identifies speakers, and does not sell recordings or transcripts, or personal information for money. Audio is used to run the call and report back; call improvement is a separate setting people can turn off, and when it is on, de-identified audio may be used to train the models behind its calling services.'
image: https://joovoice.com/og/home.jpg?v=4
layout: provider
mcp_servers:
- description: First-party hosted remote MCP server that lets an AI agent prepare an outbound phone call, review the price, approve it and read the result.
  name: JooVoice MCP server
  slug: joovoice-mcp-server
modified: '2026-12-24'
name: JooVoice
nav: Providers
network: true
overview: 'JooVoice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice, Phone Calls, and Automation.


  JooVoice''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, pricing, support, and 31 more developer resources.'
plans:
- name: JooVoice Plans Pricing
  plan_count: 4
  slug: joovoice-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: JooVoice Rate Limits
  slug: joovoice-com-rate-limits
scopes:
- name: JooVoice Scopes
  scope_count: 7
  slug: joovoice-com-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.1
      facet: regulatory
      mean: 15.1
      score: 49.1
      weight: 0.15
    base: 41.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 25.3
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 91.7
    operational_transparency: 57.1
  previous_composite: 21.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/joovoice-com/joovoice-com-2026-12-08T222206.png
security:
- kind: authentication
  name: JooVoice Authentication
  slug: joovoice-com-authentication
  summary_line: oauth2/apiKey · 2 schemes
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
- AI Agents
- MCP
website: https://joovoice.com/
---
