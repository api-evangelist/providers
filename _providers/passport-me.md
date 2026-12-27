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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 2
  name: Passport.Me Agentic Access
  operation_count: 27
  slug: passport-me-agentic-access
  summary_line: 27 operations · 12 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://passport.me
  baseurl_source: declared
  description: Product analytics beacon (fire-and-forget).
  name: Passport.Me Analytics API
  slug: passport-me-analytics-api
- baseURL: https://passport.me
  baseurl_source: declared
  description: Unauthenticated catalog + status endpoints.
  name: Passport.Me Discovery API
  slug: passport-me-discovery-api
- baseURL: https://passport.me
  baseurl_source: declared
  description: Model Context Protocol endpoint.
  name: Passport.Me MCP API
  slug: passport-me-mcp-api
- baseURL: https://passport.me
  baseurl_source: declared
  description: OAuth 2.1 DCR + token flow for remote agents.
  name: Passport.Me OAuth API
  slug: passport-me-oauth-api
- baseURL: https://passport.me
  baseurl_source: declared
  description: Session-cookie endpoints for the dashboard at my.passport.me.
  name: Passport.Me Session API
  slug: passport-me-session-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/passport-me/capabilities/passport-me-capability-edges.yml
  title: Passport.Me Business Capability Map
  type: CapabilityMap
  url: capabilities/passport-me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/passport-me/agentic-access/passport-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/passport-me-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/passport-me/rules/passport-me-rules.yml
  title: ''
  type: Spectral
  url: rules/passport-me-rules.yml
- group: design
  href: https://artifacts.apis.io/passport-me/json-ld/passport-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/passport-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/passport-me/vocabulary/passport-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/passport-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/passport-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/passport-me/data-model/passport-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/passport-me-data-model.yml
- group: build
  href: https://artifacts.apis.io/passport-me/cli/passport-me-cli.yml
  title: ''
  type: CLI
  url: cli/passport-me-cli.yml
- group: auth
  href: https://artifacts.apis.io/passport-me/authentication/passport-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/passport-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/passport-me/errors/passport-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/passport-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/passport-me/conformance/passport-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/passport-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/passport-me/llms/passport-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passport-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/passport-me/well-known/passport-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/passport-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/passport-me/hosts/passport-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/passport-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/passport-me/vendors/passport-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/passport-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://passport.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://passport.me/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://passport.me/developers
- group: docs
  title: ''
  type: APIReference
  url: https://passport.me/changelog
- group: auth
  href: https://artifacts.apis.io/passport-me/scopes/passport-me-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/passport-me-scopes.yml
- group: auth
  href: https://artifacts.apis.io/passport-me/security/passport-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passport-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://passport.me/
created: '2026-11-20'
description: Passport.Me is a platform that connects your Gmail, WhatsApp (beta), Calendar, Drive, and GitHub accounts, providing unified access to personal data across services. It integrates with AI assistants like Claude, ChatGPT, and Cursor, allowing them to retrieve live data and facts about you. The service emphasizes privacy and security while offering seamless cross‑service connectivity for developers and end‑users alike, enabling richer AI‑driven experiences and streamlined workflow automation.
image: https://passport.me/assets/passport-me-og.png?v=2
json_schemas:
- name: Catalog
  property_count: 3
  slug: passport-me-catalog
- name: Health
  property_count: 7
  slug: passport-me-health
- name: IconCatalog
  property_count: 1
  slug: passport-me-icon-catalog
- name: LandingCatalog
  property_count: 1
  slug: passport-me-landing-catalog
- name: MetricsEvent
  property_count: 3
  slug: passport-me-metrics-event
- name: Status
  property_count: 7
  slug: passport-me-status
jsonld:
- class_count: 9
  name: Passport Me Context
  property_count: 25
  slug: passport-me-context
layout: provider
modified: '2026-11-20'
name: Passport.Me
nav: Providers
network: true
overview: 'Passport.Me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Analytics API, Discovery API, MCP API, and 2 more. Tagged areas include Identity, Authentication, Artificial Intelligence, Data Integration, and Privacy.


  The Passport.Me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Passport.Me''s developer surface includes CLI, authentication, API reference, and 19 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Passport.Me API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: passport-me-rules
scopes:
- name: Passport.Me Scopes
  scope_count: 1
  slug: passport-me-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.53
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 70.7
    developer_ergonomics: 43.5
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Passport.Me Authentication
  slug: passport-me-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Passport.Me Domain Security
  slug: passport-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: get-health
  slug: passport-me-gethealth
  url: https://artifacts.apis.io/passport-me/skills/passport-me-gethealth.md
slug: passport-me
tags:
- Identity
- Authentication
- Artificial Intelligence
- Data Integration
- Privacy
website: https://passport.me/
---
