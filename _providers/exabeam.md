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
api_count: 13
apis:
- description: Manage users, roles, and permissions within the Exabeam platform.
  name: Exabeam Access Control API
  slug: exabeam-access-control-api
- description: Retrieve audit-trail and activity-log records from the platform.
  name: Exabeam Audit API
  slug: exabeam-audit-api
- description: OAuth2 token issuance and API key / secret authentication for the Exabeam API surface.
  name: Exabeam Authentication API
  slug: exabeam-authentication-api
- description: Configure and manage cloud-based log collectors.
  name: Exabeam Cloud Collectors API
  slug: exabeam-cloud-collectors-api
- description: Manage context tables and enrichment data used for detection and investigation.
  name: Exabeam Context Management API
  slug: exabeam-context-management-api
- description: Create and manage correlation rules for threat detection.
  name: Exabeam Correlation Rules API
  slug: exabeam-correlation-rules-api
- description: Manage detection rules and security content.
  name: Exabeam Detection Management API
  slug: exabeam-detection-management-api
- description: Access MITRE ATT&CK technique and tactic mappings within the platform.
  name: Exabeam MITRE ATT&CK API
  slug: exabeam-mitre-attck-api
- description: Search ingested log and event data across the platform.
  name: Exabeam Search API
  slug: exabeam-search-api
- description: Retrieve service-health status and data-consumption metrics.
  name: Exabeam Service Health and Consumption API
  slug: exabeam-service-health-and-consumption-api
- description: Configure and manage on-premises / site log collectors.
  name: Exabeam Site Collectors API
  slug: exabeam-site-collectors-api
- description: Manage cases, alerts, and investigations in Exabeam Threat Center.
  name: Exabeam Threat Center API
  slug: exabeam-threat-center-api
- description: Manage security use cases and their associated detection content.
  name: Exabeam Use Cases API
  slug: exabeam-use-cases-api
artifact_total: 19
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.exabeam.com/feed/
- group: auth
  href: https://artifacts.apis.io/exabeam/security/exabeam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exabeam-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.exabeam.com/responsible-disclosure/
- group: company
  title: ''
  type: Website
  url: https://exabeam.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.exabeam.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.exabeam.com/exabeam/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.exabeam.com/exabeam/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.exabeam.com/exabeam/docs/api-keys
- group: auth
  href: https://artifacts.apis.io/exabeam/authentication/exabeam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exabeam-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exabeam/scopes/exabeam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/exabeam-scopes.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.exabeam.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.exabeam.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://mycommunity.exabeam.com/category/forums
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Exabeam
- group: start
  title: ''
  type: Login
  url: https://developers.exabeam.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exabeam.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exabeam.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://exabeam.statuspage.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://exabeam.securitypal.com/
- group: auth
  title: ''
  type: Compliance
  url: https://exabeam.securitypal.com/
- group: agent
  href: https://artifacts.apis.io/exabeam/mcp/exabeam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exabeam-mcp.yml
- group: agent
  href: https://artifacts.apis.io/exabeam/well-known/exabeam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exabeam-well-known.yml
- group: agent
  href: https://artifacts.apis.io/exabeam/llms/exabeam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exabeam-llms.txt
- group: design
  href: https://artifacts.apis.io/exabeam/lifecycle/exabeam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exabeam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exabeam/conventions/exabeam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exabeam-conventions.yml
- group: design
  href: https://artifacts.apis.io/exabeam/conformance/exabeam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exabeam-conformance.yml
- group: auth
  href: https://artifacts.apis.io/exabeam/security/exabeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exabeam-domain-security.yml
- group: build
  href: https://artifacts.apis.io/exabeam/packages/exabeam-packages.yml
  title: ''
  type: Packages
  url: packages/exabeam-packages.yml
- group: commercial
  href: https://artifacts.apis.io/exabeam/terms/exabeam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exabeam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exabeam/privacy/exabeam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exabeam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exabeam/compliance/exabeam-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exabeam-compliance.yml
created: '2026-07-17'
description: Exabeam is a cybersecurity company that delivers faster, more accurate threat detection, investigation, and response (TDIR) through its AI-driven security operations platform. The platform combines cloud-native SIEM (security information and event management), user and entity behavioral analytics (UEBA), log management and collection, correlation and detection rules, and automated investigation workflows so security operations center (SOC) teams can monitor, triage, and respond to threats at scale. Exabeam exposes a REST API surface through its developer hub (developers.exabeam.com, hosted on ReadMe) covering access control, audit, authentication, cloud and site log collectors, context management, correlation rules, detection management, MITRE ATT&CK mappings, search, service health and consumption, threat center, and use cases. APIs are served from eight regional gateway hosts on the exabeam.cloud domain and secured with OAuth2 (API key and secret issued in the console). Exabeam
  also publishes an MCP server for agent-based access.
image: https://files.readme.io/e4416f6-small-Exabeam-2024-Logo-Color-Dark-Large-02.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: Exabeam MCP Server
  slug: exabeam
modified: '2026-10-06'
name: Exabeam
nav: Providers
network: true
overview: 'Exabeam is listed with 13 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Security, SIEM, and UEBA.


  Exabeam''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 24 more developer resources.'
random_paper: 3
scopes:
- name: Exabeam Scopes
  scope_count: 3
  slug: exabeam-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 33.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.97
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 38.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/exabeam/exabeam-2026-07-25T213833.png
security:
- kind: authentication
  name: Exabeam Authentication
  slug: exabeam-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Exabeam Domain Security
  slug: exabeam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Exabeam Vulnerability Disclosure
  slug: exabeam-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Exabeam Trust Center
  slug: exabeam-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, GDPR, CCPA, IRAP, Cyber Essentials, TRUSTe
slug: exabeam
tags:
- Company
- Cybersecurity
- Security
- SIEM
- UEBA
- Threat Detection
- Security Operations
- SOC
- Log Management
- Incident Response
website: https://exabeam.com
---
