---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Core Trustifi REST API for email, users, admin, partners, Inbound Shield and Outbound Shield, account takeover protection, threat simulation, contacts, templates and tickets. Trustifi public REST API '
  name: Trustifi API
  slug: trustifi-api
- description: Text and file sensitivity scanning (data classification). Trustifi public REST API reference (docs.trustifi.com/api). Authenticate with the x-trustifi-key and x-trustifi-secret headers issued in Accou
  name: Trustifi Data Classification API
  slug: trustifi-data-classification-api
- description: Standalone file threat scanning. Trustifi public REST API reference (docs.trustifi.com/api). Authenticate with the x-trustifi-key and x-trustifi-secret headers issued in Account Settings > API.
  name: Trustifi File Scan API
  slug: trustifi-file-scan-api
- description: Standalone link threat scanning. Trustifi public REST API reference (docs.trustifi.com/api). Authenticate with the x-trustifi-key and x-trustifi-secret headers issued in Account Settings > API.
  name: Trustifi URL Scan API
  slug: trustifi-url-scan-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/trustifi/rules/trustifi-rules.yml
  title: ''
  type: Spectral
  url: rules/trustifi-rules.yml
- group: design
  href: https://artifacts.apis.io/trustifi/vocabulary/trustifi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustifi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trustifi/conventions/trustifi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustifi-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trustifi.com/
- group: auth
  title: ''
  type: Security
  url: https://trustifi.com/anti-spam-policy/
- group: auth
  href: https://artifacts.apis.io/trustifi/authentication/trustifi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustifi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trustifi/scopes/trustifi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trustifi-scopes.yml
- group: operate
  href: https://artifacts.apis.io/trustifi/lifecycle/trustifi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trustifi-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trustifi.com/
- group: design
  href: https://artifacts.apis.io/trustifi/lifecycle/trustifi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trustifi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trustifi/conformance/trustifi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustifi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustifi/llms/trustifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustifi-llms.txt
- group: agent
  href: https://artifacts.apis.io/trustifi/mcp/trustifi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trustifi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trustifi/well-known/trustifi-url-scan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustifi-url-scan-security.txt
- group: auth
  href: https://artifacts.apis.io/trustifi/well-known/trustifi-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustifi-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/trustifi/well-known/trustifi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustifi-security.txt
- group: auth
  href: https://artifacts.apis.io/trustifi/well-known/trustifi-file-scan-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustifi-file-scan-security.txt
- group: auth
  href: https://artifacts.apis.io/trustifi/well-known/trustifi-be-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustifi-be-security.txt
- group: auth
  href: https://artifacts.apis.io/trustifi/well-known/trustifi-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustifi-app-security.txt
- group: agent
  href: https://artifacts.apis.io/trustifi/well-known/trustifi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustifi-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustifi/hosts/trustifi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trustifi-hosts.yml
- group: build
  href: https://artifacts.apis.io/trustifi/integrations/trustifi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trustifi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trustifi/vendors/trustifi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trustifi-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://trustifi.com/news/msp-journal/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trustifi
- group: auth
  href: https://artifacts.apis.io/trustifi/security/trustifi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trustifi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trustifi/security/trustifi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trustifi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trustifi/security/trustifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustifi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trustifi.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trustifi.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trustifi.com/docs/trustifi-user-onboarding-guide
- group: operate
  title: ''
  type: Support
  url: https://docs.trustifi.com/docs/opening-a-support-ticket
- group: operate
  title: ''
  type: Contact
  url: https://trustifi.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://trustifi.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://trustifi.com/get-a-quote/
- group: start
  title: ''
  type: Login
  url: https://app.trustifi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustifi.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustifi.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trustifi-corporation/
created: '2026-12-24'
description: Trustifi is an AI-powered, cloud-based email security platform. Its Inbound Shield blocks phishing, business email compromise, impersonation, spoofing, malware and zero-day threats; Outbound Shield adds data loss prevention, 256-bit AES email encryption, tracking and one-click compliance (HIPAA, GDPR, PCI and more); and it also offers collaboration protection, account takeover protection, managed detection and response, security awareness training and email archiving. Trustifi publishes a REST API reference and documentation at docs.trustifi.com and serves enterprises, small and mid-size businesses, MSPs and resellers.
image: https://docs.trustifi.com/logo-icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at be.trustifi.com over streamable HTTP requiring OAuth; 30 tools listed.
  name: Trustifi MCP Server
  slug: trustifi-mcp-server
modified: '2026-12-24'
name: Trustifi
nav: Providers
network: true
overview: 'Trustifi is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Security, Email Encryption, Phishing Protection, and Data Loss Prevention.


  The Trustifi catalog on APIs.io includes 1 Spectral governance ruleset.


  Trustifi''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Trustifi Plans Pricing
  plan_count: 0
  slug: trustifi-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Trustifi Rate Limits
  slug: trustifi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Trustifi API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: trustifi-rules
scopes:
- name: Trustifi Scopes
  scope_count: 2
  slug: trustifi-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    base: 35.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.91
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 2.0
    developer_ergonomics: 46.5
    discoverability: 91.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trustifi Authentication
  slug: trustifi-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Trustifi Domain Security
  slug: trustifi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Trustifi Vulnerability Disclosure
  slug: trustifi-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Trustifi Trust Center
  slug: trustifi-trust-center
  summary_line: ISO 27001, HIPAA, GDPR
slug: trustifi
tags:
- Company
- Email Security
- Email Encryption
- Phishing Protection
- Data Loss Prevention
- Compliance
- Cybersecurity
website: https://trustifi.com/
---
