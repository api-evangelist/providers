---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    error_semantics: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Practical help for privacy, recovery codes, reporting, message retention and AI permissions on AnonPing.
  name: AnonPing API
  slug: anonping-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/anonping-com/rules/anonping-com-rules.yml
  title: ''
  type: Spectral
  url: rules/anonping-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/anonping-com/authentication/anonping-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anonping-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/anonping-com/scopes/anonping-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/anonping-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/anonping-com/errors/anonping-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anonping-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anonping-com/conformance/anonping-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anonping-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anonping-com/well-known/anonping-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anonping-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/anonping-com/hosts/anonping-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anonping-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/anonping-com/security/anonping-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anonping-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anonping.com/
- group: docs
  title: ''
  type: Documentation
  url: https://anonping.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://anonping.com/guides/
- group: operate
  title: ''
  type: Support
  url: https://anonping.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anonping.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anonping.com/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://anonping.com/app/
- group: commercial
  href: https://artifacts.apis.io/anonping-com/terms/anonping-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anonping-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anonping-com/privacy/anonping-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anonping-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anonping-com/eligibility/anonping-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anonping-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anonping-com/ai-preferences/anonping-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anonping-com-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages are HTML only and no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL files were found.
  evidence:
  - status: 404
    url: https://anonping.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AnonPing is an anonymous chat platform for adults that enables random text conversations, friend connections, media sharing, and AI integration via MCP. Users can start chats without email or phone, keep connections, share pictures and voice messages, and post public thoughts in Time Square. The service emphasizes privacy, provides recovery codes, and offers guides on safety, privacy, and community rules.
image: https://anonping.com/favicon.svg
layout: provider
modified: '2026-11-01'
name: AnonPing
nav: Providers
network: true
overview: 'AnonPing publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Chat, Anonymous, Social, Artificial Intelligence, and Privacy.


  The AnonPing catalog on APIs.io includes 1 Spectral governance ruleset.


  AnonPing''s developer surface includes authentication, documentation, getting-started guide, support, signup flow, and 14 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: AnonPing API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: anonping-com-rules
scopes:
- name: AnonPing Scopes
  scope_count: 3
  slug: anonping-com-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.98
  coverage:
    artifact_dirs: 20
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anonping-com/anonping-com-2026-12-08T192306.png
security:
- kind: authentication
  name: AnonPing Authentication
  slug: anonping-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AnonPing Domain Security
  slug: anonping-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: anonping-com
tags:
- Chat
- Anonymous
- Social
- Artificial Intelligence
- Privacy
website: https://anonping.com/
---
