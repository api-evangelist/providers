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
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned REST API (v1 / v3) for programmatic access to Cyera's data discovery, classification, access-exposure, and risk findings. Secured with OAuth 2.0 client_credentials (Client ID + Client Secret
  name: Cyera API
  slug: cyera-api
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cyera.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.cyera.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.cyera.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://support.cyera.io/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://api.cyera.io/docs
- group: operate
  title: ''
  type: Support
  url: https://support.cyera.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.cyera.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cyera.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.cyera.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cyera.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cyera.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cyera.io
- group: operate
  href: https://artifacts.apis.io/cyera/changelog/cyera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cyera-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cyera/authentication/cyera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cyera/scopes/cyera-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cyera-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cyera/well-known/cyera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyera-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cyera/mcp/cyera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cyera-mcp.yml
- group: design
  href: https://artifacts.apis.io/cyera/conformance/cyera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyera-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.cyera.io/
- group: auth
  href: https://artifacts.apis.io/cyera/security/cyera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cyera-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cyera/security/cyera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cyera-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cyera.com/legal/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/cyera/security/cyera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyera-domain-security.yml
- group: design
  href: https://artifacts.apis.io/cyera/lifecycle/cyera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cyera-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cyera/conventions/cyera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cyera-conventions.yml
- group: agent
  href: https://artifacts.apis.io/cyera/llms/cyera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyera-llms.txt
- group: other
  href: https://artifacts.apis.io/cyera/privacy/cyera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cyera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cyera/eligibility/cyera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cyera-eligibility.yml
created: '2026-07-17'
description: Cyera is an AI-native data security company whose Data Security Posture Management (DSPM) platform discovers, classifies, and secures sensitive data across cloud service providers (AWS, GCP, Azure), SaaS applications, data warehouses, and on-premises stores using an agentless architecture that scans hundreds of petabytes without impacting performance. Cyera exposes a versioned REST API (api.cyera.io, with an EU region at api-eu.cyera.io) secured with OAuth 2.0 / OpenID Connect and short-lived JWT bearer tokens, a published Model Context Protocol server (Cyera MCP over DataPort, a per-customer managed Snowflake warehouse) for natural-language querying of data-security findings, and a SafeBase-powered trust center covering SOC 2, ISO 27001, PCI DSS, HIPAA, and GDPR. It was surfaced as a portfolio company of Lightspeed Venture Partners and enriched by the API Evangelist pipeline.
image: https://cdn.prod.website-files.com/69443372754a5005a10559a5/6992ed2b1e335ac321854654_Cyera-Protect-your-data-Secure%20AI.png
layout: provider
mcp_servers:
- description: Cyera MCP is an official Model Context Protocol server that lets any MCP-compatible AI client (Claude, Cursor, Microsoft Copilot, ChatGPT, custom agents) query Cyera's data-security intelligence in na
  name: Cyera MCP (DataPort)
  slug: cyera-mcp-dataport
modified: '2026-10-06'
name: Cyera
nav: Providers
network: true
overview: 'Cyera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Data Security, DSPM, and Data Security Posture Management.


  Cyera''s developer surface includes documentation, API reference, support, engineering blog, pricing, changelog, authentication, and 21 more developer resources.'
random_paper: 12
scopes:
- name: Cyera Scopes
  scope_count: 3
  slug: cyera-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 34.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.83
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
    developer_ergonomics: 44.2
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 38.8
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
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyera/cyera-2026-07-25T211042.png
security:
- kind: authentication
  name: Cyera Authentication
  slug: cyera-authentication
  summary_line: oauth2/openIdConnect/http · 3 schemes
- kind: domain-security
  name: Cyera Domain Security
  slug: cyera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cyera Vulnerability Disclosure
  slug: cyera-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Cyera Trust Center
  slug: cyera-trust-center
  summary_line: SOC 2, ISO/IEC 27001, PCI DSS, HIPAA, GDPR, CCPA, C5, EU-US Data Privacy Framework, VPAT
slug: cyera
tags:
- Company
- Cybersecurity
- Data Security
- DSPM
- Data Security Posture Management
- Data Classification
- Cloud Security
- Compliance
- MCP
- AI Security
website: https://www.cyera.com
---
