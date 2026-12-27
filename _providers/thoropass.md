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
- description: OAuth 2.0-secured Partner API for programmatic access to Thoropass audits, evidence requests, controls, monitoring alerts, devices, change requests, training records and vulnerability data, plus a hos
  name: Thoropass Partner API
  slug: thoropass-partner-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://thoropass.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.thoropass.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.thoropass.com/mcp
- group: operate
  title: ''
  type: Support
  url: https://help.thoropass.com/
- group: company
  title: ''
  type: Blog
  url: https://www.thoropass.com/learn/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thoropass.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.thoropass.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thoropass.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thoropass.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.thoropass.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.thoropass.com/
- group: auth
  href: https://artifacts.apis.io/thoropass/authentication/thoropass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thoropass-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thoropass/scopes/thoropass-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/thoropass-scopes.yml
- group: agent
  href: https://artifacts.apis.io/thoropass/mcp/thoropass-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thoropass-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thoropass/well-known/thoropass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thoropass-well-known.yml
- group: design
  href: https://artifacts.apis.io/thoropass/conventions/thoropass-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thoropass-conventions.yml
- group: design
  href: https://artifacts.apis.io/thoropass/conformance/thoropass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thoropass-conformance.yml
- group: design
  href: https://artifacts.apis.io/thoropass/lifecycle/thoropass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thoropass-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/thoropass/security/thoropass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thoropass-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/thoropass/llms/thoropass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thoropass-llms.txt
- group: commercial
  href: https://artifacts.apis.io/thoropass/terms/thoropass-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thoropass-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thoropass/privacy/thoropass-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thoropass-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thoropass/compliance/thoropass-compliance.yml
  title: ''
  type: Attestations
  url: compliance/thoropass-compliance.yml
- group: other
  href: https://artifacts.apis.io/thoropass/eligibility/thoropass-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thoropass-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thoropass/ai-preferences/thoropass-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thoropass-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thoropass/data-license/thoropass-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thoropass-data-license.yml
created: '2026-07-17'
description: Thoropass is an auditor-led, AI-powered compliance and audit automation platform that combines software with expert auditor services. Its products span continuous compliance monitoring and alerting, automated evidence collection, a global control library, vulnerability scanning, and CREST-accredited penetration testing, helping companies achieve and maintain SOC 2, ISO 27001, HIPAA, PCI DSS and HITRUST. For developers and integration partners, Thoropass exposes a Partner API secured with OAuth 2.0 (Authorization Code + PKCE, refresh tokens, and RFC 7591 dynamic client registration) and a hosted, OAuth-protected Model Context Protocol (MCP) server for AI-agent access to audits, evidence requests, controls, alerts, devices and vulnerability data. Thoropass (formerly Laika) is backed by Bain Capital Ventures.
image: https://cdn.prod.website-files.com/6891db6efb3a962d3fcde7ae/689b377ec946ba9bb8d243f7_Thoropass_Website_OrO-Way-Hero-1.webp
layout: provider
mcp_servers:
- description: Remote MCP server at api.thoropass.com over HTTP.
  name: Thoropass MCP Server
  slug: thoropass
modified: '2026-07-21'
name: Thoropass
nav: Providers
network: true
overview: 'Thoropass is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Compliance, Compliance Automation, and Audit.


  Thoropass'' developer surface includes documentation, API reference, support, engineering blog, pricing, authentication, and 20 more developer resources.'
random_paper: 35
scopes:
- name: Thoropass Scopes
  scope_count: 24
  slug: thoropass-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 28.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thoropass/thoropass-2026-09-02T163551.png
security:
- kind: authentication
  name: Thoropass Authentication
  slug: thoropass-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Thoropass Domain Security
  slug: thoropass-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Thoropass Trust Center
  slug: thoropass-trust-center
  summary_line: trust center published
slug: thoropass
tags:
- Company
- Fintech
- Compliance
- Compliance Automation
- Audit
- Security
- Cybersecurity
- GRC
- SOC 2
- MCP
website: https://thoropass.com/
---
