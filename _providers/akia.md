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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Akia's REST API (version 3, with version 4 resources for mini apps and reservations) for creating and searching customers and reservations, sending guest messages, reading properties, generating and r
  name: Akia API
  slug: akia-api
- description: Akia's remote Model Context Protocol server, advertised through RFC 9728 OAuth protected-resource metadata at api.akia.com and sys.akia.com. The endpoint requires a Bearer token issued by the Akia aut
  name: Akia MCP Server
  slug: akia-mcp
artifact_total: 11
asyncapis:
- description: ''
  name: Akia Webhooks
  slug: akia-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/akia/plans/akia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akia-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/akia/security/akia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/akia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/akia/security/akia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/akia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/akia/security/akia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.akia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.akia.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.akia.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.akia.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.akia.com/docs/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.akia.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.akia.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.akia.com/demo
- group: start
  title: ''
  type: Login
  url: https://sys.akia.ai
- group: operate
  title: ''
  type: Support
  url: https://www.akia.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.akia.com/msa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.akia.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.akia.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.akia.com/security
- group: build
  title: ''
  type: Integrations
  url: https://www.akia.com/marketplace
- group: agent
  href: https://artifacts.apis.io/akia/well-known/akia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/akia-well-known.yml
- group: auth
  href: https://artifacts.apis.io/akia/well-known/akia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/akia-security.txt
- group: agent
  href: https://artifacts.apis.io/akia/llms/akia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akia-llms.txt
- group: agent
  href: https://artifacts.apis.io/akia/mcp/akia-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/akia-mcp.yml
- group: auth
  href: https://artifacts.apis.io/akia/authentication/akia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/akia/scopes/akia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/akia-scopes.yml
- group: design
  href: https://artifacts.apis.io/akia/conformance/akia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akia-conformance.yml
- group: design
  href: https://artifacts.apis.io/akia/lifecycle/akia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/akia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/akia/conventions/akia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/akia-conventions.yml
- group: design
  href: https://artifacts.apis.io/akia/components/akia-components.yml
  title: ''
  type: Components
  url: components/akia-components.yml
- group: design
  href: https://artifacts.apis.io/akia/data-model/akia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akia-data-model.yml
- group: design
  href: https://artifacts.apis.io/akia/asyncapi/akia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/akia-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/akia/terms/akia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/akia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/akia/privacy/akia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/akia/compliance/akia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/akia-compliance.yml
- group: other
  href: https://artifacts.apis.io/akia/eligibility/akia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/akia-eligibility.yml
created: '2026-08-06'
description: Akia (The Akia Syndicate) is a San Francisco based hospitality technology company whose AI agent platform automates the guest lifecycle for hotels and vacation rentals — guest messaging over SMS/WhatsApp/web chat, an AI voice agent, digital check-in and pre-registration through Mini Apps, guidebooks, upsells, tipping, tasks, team chat, keyless entry, surveys, reputation management and marketing campaigns. Akia synchronizes with more than fifty property management, smart-lock, payment and operations systems (Opera, Mews, Cloudbeds, Apaleo, StayNTouch, Track, Guesty, RemoteLock, Brivo, Salto KS, Veriff, Stripe) and exposes a partner-gated REST API at api.akia.com/v3 with OAuth 2.0 authorization, a published scope catalog, outbound webhook subscriptions, an embeddable web chat and partner embed SDK, and a remote MCP server at sys.akia.ai/mcp for agent access.
finops:
- has_sources: true
  method: derived
  name: Akia Finops
  primary_unit: ''
  service_category: ''
  slug: akia-finops
  template: true
image: https://www.akia.com/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at sys.akia.ai over HTTP.
  name: Akia MCP Server
  slug: akia
modified: '2026-08-06'
name: Akia
nav: Providers
network: true
overview: 'Akia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Vacation Rentals, and Guest Experience.


  The Akia catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Akia''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 28 more developer resources.'
plans:
- name: Akia Plans Pricing
  plan_count: 3
  slug: akia-plans-pricing
random_paper: 6
scopes:
- name: Akia Scopes
  scope_count: 16
  slug: akia-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    base: 48.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 53.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akia/akia-2026-08-07T161133.png
security:
- kind: authentication
  name: Akia Authentication
  slug: akia-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: Akia Domain Security
  slug: akia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Akia Vulnerability Disclosure
  slug: akia-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Akia Trust Center
  slug: akia-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA
slug: akia
tags:
- Company
- Hospitality
- Hotels
- Vacation Rentals
- Guest Experience
- Messaging
- Artificial Intelligence
- Agents
- Property Management
- Check-in
website: https://www.akia.com/
---
