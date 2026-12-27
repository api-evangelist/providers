---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL-based public API for The Onapsis Platform. Introduced with support for Assess (vulnerability and scan results) and preliminary support for Comply, it powers third-party integrations with ticke
  name: Onapsis Platform API
  slug: platform-graphql
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/onapsis/mcp/onapsis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onapsis-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://onapsis.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/onapsis_stock/
- group: docs
  title: ''
  type: Documentation
  url: https://onapsis.com/platform/
- group: operate
  title: ''
  type: Support
  url: https://onapsis.com/support/
- group: company
  title: ''
  type: Blog
  url: https://onapsis.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://onapsis.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Onapsis
- group: start
  title: ''
  type: Login
  url: https://onapsis.com/customer-portal/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onapsis.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onapsis.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://onapsis.com/security-vulnerability-reporting-guidelines/
- group: auth
  title: ''
  type: Compliance
  url: https://onapsis.com/compliance-resources/
- group: agent
  href: https://artifacts.apis.io/onapsis/llms/onapsis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onapsis-llms.txt
- group: auth
  href: https://artifacts.apis.io/onapsis/security/onapsis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onapsis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onapsis/security/onapsis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onapsis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onapsis/security/onapsis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onapsis-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/onapsis/changelog/onapsis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onapsis-changelog.yml
- group: design
  href: https://artifacts.apis.io/onapsis/conformance/onapsis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onapsis-conformance.yml
- group: auth
  href: https://artifacts.apis.io/onapsis/authentication/onapsis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onapsis-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/onapsis/terms/onapsis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onapsis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onapsis/privacy/onapsis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onapsis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onapsis/compliance/onapsis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/onapsis-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/onapsis/data-license/onapsis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onapsis-data-license.yml
created: '2026-08-04'
description: Onapsis is a cybersecurity and compliance company for business-critical applications — SAP, Oracle and Salesforce — headquartered in Boston with offices in Buenos Aires and Heidelberg. The Onapsis Platform delivers vulnerability management (Assess), threat detection and response (Defend), secure SAP development and transport control (Control), continuous compliance (Comply) and an AI-driven Security Advisor, backed by the threat intelligence produced by Onapsis Research Labs. The platform exposes a GraphQL-based public API for third-party integrations, custom reporting and workflow automation, authenticated with a UI-generated API key exchanged for a bearer token; the API is served from each customer's own Onapsis console rather than from a shared multi-tenant host, and the API reference is published inside the customer portal. Onapsis previewed an MCP Gateway for SAP Security in March 2026 to let corporate-sanctioned AI agents invoke platform capabilities and Research Labs
  threat intelligence.
image: https://onapsis.com/wp-content/uploads/Onapsis-Featured-Image.png
layout: provider
mcp_servers:
- description: Onapsis announced "The MCP Gateway for SAP Security" (also referred to as the Onapsis Agentic Gateway) on 17 March 2026 — a Model Context Protocol interface that lets corporate-sanctioned AI agents in
  name: The MCP Gateway for SAP Security
  slug: the-mcp-gateway-for-sap-security
modified: '2026-08-04'
name: Onapsis
nav: Providers
network: true
overview: 'Onapsis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Application Security, Vulnerability Management, and Compliance.


  Onapsis'' developer surface includes documentation, support, engineering blog, changelog, authentication, and 19 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 29.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.95
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 27.9
    discoverability: 71.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onapsis/onapsis-2026-08-07T190215.png
security:
- kind: authentication
  name: Onapsis Authentication
  slug: onapsis-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Onapsis Domain Security
  slug: onapsis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Onapsis Vulnerability Disclosure
  slug: onapsis-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Onapsis Trust Center
  slug: onapsis-trust-center
  summary_line: ISO/IEC 27001:2022, O-TTPS (ISO/IEC 20243:2023), SOC 1 Type II, SOC 2 Type II, TISAX AL3, EU-US Data Privacy Framework, Veracode Verified
slug: onapsis
tags:
- Company
- Cybersecurity
- Application Security
- Vulnerability Management
- Compliance
- SAP
- ERP
- Threat Detection
- GraphQL
- Enterprise Software
website: https://onapsis.com/
---
