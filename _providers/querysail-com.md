---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 37.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted MCP servers exposing Google Search Console and Google Analytics 4 data to AI assistants.
  name: QuerySail MCP API
  slug: querysail-mcp-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/querysail-com/mcp/querysail-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/querysail-com-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/querysail-com/plans/querysail-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/querysail-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://querysail.com/support#security
- group: auth
  href: https://artifacts.apis.io/querysail-com/authentication/querysail-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/querysail-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/querysail-com/scopes/querysail-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/querysail-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/querysail-com/conformance/querysail-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/querysail-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/querysail-com/llms/querysail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/querysail-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/querysail-com/well-known/querysail-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/querysail-com-security.txt
- group: auth
  href: https://artifacts.apis.io/querysail-com/well-known/querysail-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/querysail-com-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/querysail-com/well-known/querysail-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/querysail-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/querysail-com/hosts/querysail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/querysail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/querysail-com/vendors/querysail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/querysail-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://querysail.com/google-search-console#connect
- group: auth
  href: https://artifacts.apis.io/querysail-com/security/querysail-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/querysail-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/querysail-com/security/querysail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/querysail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://querysail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://querysail.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://querysail.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://querysail.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://querysail.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://querysail.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://querysail.com/api/auth/sign-in?screen=sign-up&returnPathname=%2Fonboarding
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/querysail
- group: commercial
  href: https://artifacts.apis.io/querysail-com/terms/querysail-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/querysail-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/querysail-com/privacy/querysail-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/querysail-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/querysail-com/ai-preferences/querysail-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/querysail-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/querysail/querysail-gsc
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/querysail/querysail-ga4
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://querysail.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-30'
  detail: Provider documentation lists MCP endpoints but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://querysail.com/.well-known/ai-catalog.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: QuerySail provides hosted Managed Compute Platform (MCP) servers that expose Google Search Console and Google Analytics 4 data to AI assistants such as ChatGPT, Claude, and Codex. Users can connect their Google accounts without creating a Google Cloud project, enjoy a 7‑day free trial, and pay a simple monthly fee for unlimited property connections. The service includes a sign‑up flow, support resources, pricing details, and clear privacy and terms documentation, all hosted at querysail.com.
image: https://querysail.com/og.png
layout: provider
modified: '2026-10-30'
name: querysail-com
nav: Providers
network: true
overview: 'querysail-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Google Search Console, Google Analytics, AI Assistant, and Software-as-a-Service.


  querysail-com''s developer surface includes authentication, getting-started guide, documentation, pricing, support, signup flow, and 23 more developer resources.'
plans:
- name: querysail-com Plans Pricing
  plan_count: 1
  slug: querysail-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: querysail-com Rate Limits
  slug: querysail-com-rate-limits
scopes:
- name: querysail-com Scopes
  scope_count: 3
  slug: querysail-com-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.18
      facet: regulatory
      mean: 17.9
      score: 39.1
      weight: 0.15
    base: 34.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.18
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/querysail-com/querysail-com-2026-11-03T141824.png
security:
- kind: authentication
  name: querysail-com Authentication
  slug: querysail-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: querysail-com Domain Security
  slug: querysail-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: querysail-com Vulnerability Disclosure
  slug: querysail-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: querysail-com
tags:
- MCP
- Google Search Console
- Google Analytics
- AI Assistant
- Software-as-a-Service
website: https://querysail.com/
---
