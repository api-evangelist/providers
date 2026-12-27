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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) at https://cluvi.ai/mcp, published in the official MCP Registry as ai.cluvi/mcp, whose tools manage a restaurant's Cluvi AI account (guest chats,
  name: Cluvi AI MCP Server
  slug: cluvi-ai-mcp-server
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/cluvi-ai/conventions/cluvi-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cluvi-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cluvi-ai/authentication/cluvi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cluvi-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cluvi-ai/scopes/cluvi-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cluvi-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/cluvi-ai/conformance/cluvi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cluvi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cluvi-ai/llms/cluvi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cluvi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cluvi-ai/well-known/cluvi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cluvi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cluvi-ai/hosts/cluvi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cluvi-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cluvi-ai/integrations/cluvi-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cluvi-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cluvi-ai/vendors/cluvi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cluvi-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cluvi-ai/security/cluvi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cluvi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cluvi.ai/
- group: operate
  title: ''
  type: Support
  url: https://cluvi.ai/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cluvi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cluvi.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/cluvi-ai/terms/cluvi-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cluvi-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cluvi-ai/privacy/cluvi-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cluvi-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cluvi-ai/eligibility/cluvi-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cluvi-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cluvi-ai/ai-preferences/cluvi-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cluvi-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cluvi-ai/data-license/cluvi-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cluvi-ai-data-license.yml
created: '2026-11-04'
description: Cluvi AI is a software-as-a-service platform for restaurants that brings guest conversations from WhatsApp and other connected channels into one inbox, runs an AI receptionist that answers diners and takes reservation requests and delivery orders, and sends WhatsApp campaigns. The service is offered in Spanish and English, is operated by Braintu Inc. (Wilmington, Delaware) in partnership with Cluvi (cluvi.com), and publishes a remote MCP server (ai.cluvi/mcp) in the official MCP Registry for managing guest chats, reservations, menu and the AI receptionist.
image: https://cluvi.ai/brand/cluvi/og-image-en.png?v=2
layout: provider
modified: '2026-11-04'
name: Cluvi AI
nav: Providers
network: true
overview: 'Cluvi AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Hospitality, Reservations, and WhatsApp.


  Cluvi AI''s developer surface includes authentication, support, and 17 more developer resources.'
plans:
- name: Cluvi AI Plans Pricing
  plan_count: 0
  slug: cluvi-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Cluvi AI Rate Limits
  slug: cluvi-ai-rate-limits
scopes:
- name: Cluvi AI Scopes
  scope_count: 2
  slug: cluvi-ai-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.3
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cluvi AI Authentication
  slug: cluvi-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cluvi AI Domain Security
  slug: cluvi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cluvi-ai
tags:
- Company
- Restaurant
- Hospitality
- Reservations
- WhatsApp
- Messaging
- AI Receptionist
- MCP
website: https://cluvi.ai/
---
