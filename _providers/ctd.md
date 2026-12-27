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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Simple REST API exposing the full Connect The Dots relationship graph — reachable people and companies, warm paths to a target (including natural-language and stage-filtered path search), recent job c
  name: CTD Paths API
  slug: ctd-paths-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/ctd/mcp/ctd-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/ctd-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ctd/mcp/ctd-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ctd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ctd/llms/ctd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctd-llms.txt
- group: agent
  href: https://artifacts.apis.io/ctd/well-known/ctd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ctd-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ctd/authentication/ctd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ctd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ctd/scopes/ctd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ctd-scopes.yml
- group: design
  href: https://artifacts.apis.io/ctd/conventions/ctd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ctd-conventions.yml
- group: design
  href: https://artifacts.apis.io/ctd/conformance/ctd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ctd-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ctd/security/ctd-trust-center.yml
  title: ''
  type: Compliance
  url: security/ctd-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ctd/lifecycle/ctd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ctd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ctd/data-model/ctd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ctd-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ctd/security/ctd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ctd-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ctd/security/ctd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ctd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ctd/security/ctd-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ctd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ctd/security/ctd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctd-domain-security.yml
- group: docs
  title: ''
  type: APIReference
  url: https://ctd.ai/integrations-api
- group: docs
  title: ''
  type: Documentation
  url: https://ctd.ai/integrations-api
- group: commercial
  title: ''
  type: Pricing
  url: https://ctd.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://ctd.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://ctd.ai/faqs
- group: start
  title: ''
  type: SignUp
  url: https://app.ctd.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ctd.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ctd.ai/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://ctd.ai
- group: commercial
  href: https://artifacts.apis.io/ctd/terms/ctd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ctd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ctd/privacy/ctd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ctd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ctd/compliance/ctd-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ctd-compliance.yml
- group: other
  href: https://artifacts.apis.io/ctd/eligibility/ctd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ctd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ctd/ai-preferences/ctd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ctd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ctd/data-license/ctd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ctd-data-license.yml
created: '2026-07-17'
description: Connect The Dots (CTD) is a relationship intelligence platform that scores every relationship across a team's network — from real two-way email and LinkedIn activity — to surface the warmest introduction path to any person or company. It merges everyone's contacts into one deduplicated "Supergraph," routes intros through the best-connected colleague (including "ghost emails" sent on their behalf), tracks job changes, and activates the network for sales, recruiting, and VC/PE deal sourcing. Everything in the app is exposed through a simple two-header REST API and a hosted MCP server for AI clients like Claude and Cursor. Backed by Norwest Venture Partners.
image: https://ctd.ai/assets/images/og-default.png
layout: provider
mcp_servers:
- description: Official hosted/remote MCP server for Connect The Dots. Lets any MCP-compatible AI client (Claude, Cursor) query your relationship graph — find warm paths to a person or company, identify decision-mak
  name: Connect The Dots
  slug: connect-the-dots
modified: '2026-07-18'
name: Connect The Dots
nav: Providers
network: true
overview: 'Connect The Dots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Relationship Intelligence, Sales, Warm Introductions, and Network Graph.


  Connect The Dots'' developer surface includes authentication, API reference, documentation, pricing, engineering blog, support, signup flow, and 23 more developer resources.'
random_paper: 35
scopes:
- name: Connect The Dots Scopes
  scope_count: 2
  slug: ctd-scopes
  summary_line: 2 scopes · authorization_code
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 30.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.57
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ctd/ctd-2026-07-25T210842.png
security:
- kind: authentication
  name: Connect The Dots Authentication
  slug: ctd-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Connect The Dots Domain Security
  slug: ctd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Connect The Dots Vulnerability Disclosure
  slug: ctd-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Connect The Dots Trust Center
  slug: ctd-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA
slug: ctd
tags:
- Company
- Relationship Intelligence
- Sales
- Warm Introductions
- Network Graph
- CRM
- MCP
- Venture Capital
website: https://ctd.ai
---
