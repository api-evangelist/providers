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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.aivyro.io
  baseurl_source: declared
  description: 'Aivyro API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: Aivyro API
  slug: aivyro-io-api
artifact_total: 19
common:
- group: auth
  href: https://artifacts.apis.io/aivyro-io/well-known/aivyro-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aivyro-io-www-security.txt
- group: operate
  href: https://artifacts.apis.io/aivyro-io/rate-limits/aivyro-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aivyro-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aivyro-io/plans/aivyro-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aivyro-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aivyro-io/rules/aivyro-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aivyro-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aivyro-io/json-ld/aivyro-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aivyro-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aivyro-io/vocabulary/aivyro-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aivyro-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aivyro-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aivyro-io/data-model/aivyro-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aivyro-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/aivyro-io/conventions/aivyro-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aivyro-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aivyro-io/conventions/aivyro-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aivyro-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://aivyro.io
- group: auth
  href: https://artifacts.apis.io/aivyro-io/authentication/aivyro-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aivyro-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aivyro-io/scopes/aivyro-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aivyro-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/aivyro-io/errors/aivyro-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aivyro-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aivyro-io/conformance/aivyro-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aivyro-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aivyro-io/llms/aivyro-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivyro-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aivyro-io/mcp/aivyro-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aivyro-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aivyro-io/well-known/aivyro-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aivyro-io-security.txt
- group: auth
  href: https://artifacts.apis.io/aivyro-io/well-known/aivyro-io-aivyro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aivyro-io-aivyro-security.txt
- group: agent
  href: https://artifacts.apis.io/aivyro-io/well-known/aivyro-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aivyro-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aivyro-io/hosts/aivyro-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aivyro-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aivyro-io/vendors/aivyro-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aivyro-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aivyro.io
- group: start
  title: ''
  type: Login
  url: https://app.aivyro.io/login
- group: auth
  href: https://artifacts.apis.io/aivyro-io/security/aivyro-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aivyro-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aivyro-io/security/aivyro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivyro-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aivyro.io/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://knowledge.aivyro.io/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.aivyro.io/en
- group: docs
  title: ''
  type: APIReference
  url: https://www.aivyro.io/en
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aivyro.io/en/demo
- group: operate
  title: ''
  type: Support
  url: https://knowledge.aivyro.io/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aivyro.io/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.aivyro.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.aivyro.io/en/privacy
- group: commercial
  href: https://artifacts.apis.io/aivyro-io/terms/aivyro-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aivyro-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aivyro-io/privacy/aivyro-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aivyro-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aivyro-io/eligibility/aivyro-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aivyro-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aivyro-io/ai-preferences/aivyro-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aivyro-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aivyro-io/data-license/aivyro-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aivyro-io-data-license.yml
created: '2026-11-01'
description: Aivyro is an AI‑powered revenue engineering platform that connects sales channels, CRM systems, and communication tools into a unified workflow. It uses specialized agents to identify opportunities, coordinate decisions, and execute actions, providing forecasting, analytics, and automation to accelerate revenue growth. Founded by Giovanni Colognesi and Armando Rodrigues, Aivyro offers modules for CRM, conversations, outbound prospecting, intelligence, and analytics, all governed by evidence‑backed AI.
finops:
- has_sources: true
  method: derived
  name: Aivyro Finops
  primary_unit: seat
  service_category: ''
  slug: aivyro-io-finops
  template: false
image: https://www.aivyro.io/en/opengraph-image
json_schemas:
- name: GetResponse
  property_count: 3
  slug: aivyro-io-get-response
- name: PostAivyroHooksRequest
  property_count: 2
  slug: aivyro-io-post-aivyro-hooks-request
jsonld:
- class_count: 2
  name: Aivyro Io Context
  property_count: 5
  slug: aivyro-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.aivyro.io.
  name: Aivyro MCP Server
  slug: aivyro-io-mcp-yml
modified: '2026-11-01'
name: Aivyro
nav: Providers
network: true
overview: 'Aivyro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Revenue Engineering, Platform, CRM, and Analytics.


  The Aivyro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aivyro''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 34 more developer resources.'
plans:
- name: Aivyro Plans Pricing
  plan_count: 5
  slug: aivyro-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Aivyro Rate Limits
  slug: aivyro-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Aivyro API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: aivyro-io-rules
scopes:
- name: Aivyro Scopes
  scope_count: 19
  slug: aivyro-io-scopes
  summary_line: 19 scopes
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 15.1
      score: 39.5
      weight: 0.15
    base: 53.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.16
  coverage:
    artifact_dirs: 39
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aivyro-io/aivyro-io-2026-12-08T191828.png
security:
- kind: authentication
  name: Aivyro Authentication
  slug: aivyro-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aivyro Domain Security
  slug: aivyro-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Aivyro Vulnerability Disclosure
  slug: aivyro-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: first-session
  slug: aivyro-io-first-session
  url: https://artifacts.apis.io/aivyro-io/skills/aivyro-io-first-session.md
- name: log-followup
  slug: aivyro-io-log-followup
  url: https://artifacts.apis.io/aivyro-io/skills/aivyro-io-log-followup.md
- name: overview
  slug: aivyro-io-overview
  url: https://artifacts.apis.io/aivyro-io/skills/aivyro-io-overview.md
- name: prep-meeting
  slug: aivyro-io-prep-meeting
  url: https://artifacts.apis.io/aivyro-io/skills/aivyro-io-prep-meeting.md
- name: triage-inbox
  slug: aivyro-io-triage-inbox
  url: https://artifacts.apis.io/aivyro-io/skills/aivyro-io-triage-inbox.md
- name: update-deal
  slug: aivyro-io-update-deal
  url: https://artifacts.apis.io/aivyro-io/skills/aivyro-io-update-deal.md
slug: aivyro-io
tags:
- Artificial Intelligence
- Revenue Engineering
- Platform
- CRM
- Analytics
website: https://www.aivyro.io/en
---
