---
access_model:
  confidence: high
  label: Self-serve signup, paid plans from $30/user/month
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://www.docsend.com/pricing/
  - https://www.docsend.com/signup
  - authentication
  trial: true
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
    consent_identity: false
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
  score: 46.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DocSend's hosted Model Context Protocol server — the only programmatic surface DocSend publishes. An MCP client POSTs Streamable-HTTP JSON-RPC to https://docsend.com/mcp (also reachable at https://mcp
  name: DocSend MCP Server
  slug: docsend-mcp-server
artifact_total: 12
asyncapis:
- description: ''
  name: Docsend Events
  slug: docsend-events
common:
- group: agent
  href: https://artifacts.apis.io/docsend/mcp/docsend-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docsend-mcp.yml
- group: agent
  href: https://artifacts.apis.io/docsend/well-known/docsend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docsend-well-known.yml
- group: auth
  href: https://artifacts.apis.io/docsend/authentication/docsend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/docsend-authentication.yml
- group: auth
  href: https://artifacts.apis.io/docsend/scopes/docsend-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/docsend-scopes.yml
- group: design
  href: https://artifacts.apis.io/docsend/conformance/docsend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docsend-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.docsend.com/trust-center/compliance
- group: auth
  href: https://artifacts.apis.io/docsend/security/docsend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/docsend-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/docsend/security/docsend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docsend-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/docsend/llms/docsend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docsend-llms.txt
- group: design
  href: https://artifacts.apis.io/docsend/lifecycle/docsend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/docsend-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dropbox.com/
- group: build
  href: https://artifacts.apis.io/docsend/packages/docsend-packages.yml
  title: ''
  type: Packages
  url: packages/docsend-packages.yml
- group: commercial
  href: https://artifacts.apis.io/docsend/plans/docsend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docsend-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/docsend/rate-limits/docsend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/docsend-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/docsend/security/docsend-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docsend-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://app.intigriti.com/programs/dropbox/dropbox-vdp
- group: company
  title: ''
  type: Website
  url: https://www.docsend.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docsend.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.docsend.com/signup
- group: start
  title: ''
  type: Login
  url: https://docsend.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.docsend.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docsend.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.docsend.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.docsend.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docsend
- group: commercial
  href: https://artifacts.apis.io/docsend/terms/docsend-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/docsend-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/docsend/privacy/docsend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/docsend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/docsend/compliance/docsend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/docsend-compliance.yml
- group: other
  href: https://artifacts.apis.io/docsend/eligibility/docsend-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/docsend-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/docsend/ai-preferences/docsend-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/docsend-ai-preferences.yml
created: '2026-07-17'
description: DocSend is a secure document sharing and analytics platform, now part of Dropbox, used by sales, marketing, and fundraising teams to share pitch decks, sales collateral, and confidential documents through trackable links. It provides page-by-page viewer analytics, granular access controls (email verification, passcodes, expiration, watermarking), virtual data rooms, and e-signature. DocSend was surfaced as a portfolio company of Cowboy Ventures, DCM Ventures, and Uncork Capital and enriched by the API Evangelist pipeline. DocSend publishes no public REST API and no OpenAPI; its only programmatic surface is a live, OAuth-secured hosted Model Context Protocol (MCP) server at https://docsend.com/mcp, backed by RFC 8414 authorization-server discovery, RFC 9728 protected-resource metadata, dynamic client registration (RFC 7591), and mandatory PKCE. In August 2026 DocSend replaced the server's two coarse mcp:read / mcp:write scopes with five resource-scoped ones — documents:read,
  spaces:read, spaces:write, analytics:read, contacts:read.
finops:
- has_sources: true
  method: derived
  name: DocSend Finops
  primary_unit: user
  service_category: ''
  slug: docsend-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docsend.png
layout: provider
mcp_servers:
- description: Remote MCP server at docsend.com over HTTP.
  name: DocSend MCP Server
  slug: docsend
modified: '2026-08-14'
name: DocSend
nav: Providers
network: true
overview: 'DocSend is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Document Sharing, Sales Enablement, and Analytics.


  The DocSend catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  DocSend''s developer surface includes authentication, pricing, signup flow, support, engineering blog, and 25 more developer resources.'
plans:
- name: DocSend Plans Pricing
  plan_count: 4
  slug: docsend-plans-pricing
- name: DocSend Price Estimates
  plan_count: 0
  slug: docsend-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: DocSend Rate Limits
  slug: docsend-rate-limits
scopes:
- name: DocSend Scopes
  scope_count: 5
  slug: docsend-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 45.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.66
  coverage:
    artifact_dirs: 26
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 49.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/docsend/docsend-2026-08-17T123407.png
security:
- kind: authentication
  name: DocSend Authentication
  slug: docsend-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: DocSend Domain Security
  slug: docsend-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DocSend Vulnerability Disclosure
  slug: docsend-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: DocSend Trust Center
  slug: docsend-trust-center
  summary_line: SOC 1, SOC 2, SOC 3, ISO/IEC 27001, ISO/IEC 27017:2015, ISO/IEC 27018:2019, ISO/IEC 27701, ISO 22301, PCI DSS, HIPAA, CSA STAR Level 2, GDPR, CCPA, EU Cloud CoC, EU-US DPF, ISMAP
slug: docsend
tags:
- Company
- Enterprise
- Document Sharing
- Sales Enablement
- Analytics
- Virtual Data Room
- E-Signature
- MCP
- Dropbox
website: https://www.docsend.com
---
