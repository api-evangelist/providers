---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Connect any MCP agent to Team0 at api.team0.ai/v1/mcp, or read the same understanding from your product over HTTP. Per-agent access, scoped reads.
  name: Team0 External API
  slug: team0-external-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/team0-ai/mcp/team0-ai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/team0-ai-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/team0-ai/rules/team0-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/team0-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/team0-ai/json-ld/team0-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/team0-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/team0-ai/vocabulary/team0-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/team0-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/team0-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/team0-ai/data-model/team0-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/team0-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/team0-ai/conventions/team0-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/team0-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/team0-ai/conventions/team0-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/team0-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/team0-ai/authentication/team0-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/team0-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/team0-ai/scopes/team0-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/team0-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/team0-ai/errors/team0-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/team0-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/team0-ai/conformance/team0-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/team0-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/team0-ai/llms/team0-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/team0-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/team0-ai/well-known/team0-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/team0-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/team0-ai/hosts/team0-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/team0-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/team0-ai/vendors/team0-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/team0-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://team0.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://team0.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://team0.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://team0.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://team0.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://team0.ai/developers
- group: auth
  href: https://artifacts.apis.io/team0-ai/security/team0-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/team0-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://team0.ai/
- group: operate
  title: ''
  type: Support
  url: https://team0.ai/support
- group: commercial
  title: ''
  type: Pricing
  url: https://team0.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://team0.ai/product
- group: start
  title: ''
  type: GettingStarted
  url: https://team0.ai/product
- group: commercial
  href: https://artifacts.apis.io/team0-ai/terms/team0-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/team0-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/team0-ai/privacy/team0-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/team0-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/team0-ai/eligibility/team0-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/team0-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/team0-ai/ai-preferences/team0-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/team0-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/team0-ai/data-license/team0-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/team0-ai-data-license.yml
created: '2026-10-30'
description: 'Team0 builds a brain for a company’s AI agents: one for each person and one for the company, kept current from the work itself and installed in the company’s own cloud. It gives every employee a brain and one to the company, learns from meetings, tools and AI chats, and keeps decisions, promises and changes current for every agent your team uses, in your cloud or ours.'
image: https://team0.ai/logo/logo_color.png
jsonld:
- class_count: 85
  name: Team0 Ai Context
  property_count: 228
  slug: team0-ai-context
layout: provider
modified: '2026-10-30'
name: team0-ai
nav: Providers
network: true
overview: 'team0-ai publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Knowledge Management, and Automation.


  The team0-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  team0-ai''s developer surface includes authentication, engineering blog, API reference, support, pricing, documentation, getting-started guide, and 26 more developer resources.'
plans:
- name: team0-ai Plans Pricing
  plan_count: 0
  slug: team0-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: team0-ai Rate Limits
  slug: team0-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: team0-ai API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: team0-ai-rules
scopes:
- name: team0-ai Scopes
  scope_count: 26
  slug: team0-ai-scopes
  summary_line: 26 scopes
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 15.1
      score: 35.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.38
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 33.3
    contract_quality: 17.5
    developer_ergonomics: 52.8
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/team0-ai/team0-ai-2026-11-03T144346.png
security:
- kind: authentication
  name: team0-ai Authentication
  slug: team0-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: team0-ai Domain Security
  slug: team0-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: team0-ai
tags:
- Company
- Artificial Intelligence
- Enterprise
- Knowledge Management
- Automation
website: https://team0.ai/
---
