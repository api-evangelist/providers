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
    cli: half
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
  score: 8.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.keyfactor.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.keyfactor.com/keyfactor-for-developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keyfactor.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.keyfactor.com/solution-areas/latest/get-started-with-pki-and-signing
- group: operate
  title: ''
  type: Support
  url: https://support.keyfactor.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.keyfactor.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Keyfactor
- group: start
  title: ''
  type: SignUp
  url: https://www.keyfactor.com/try-ejbca-enterprise/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keyfactor.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/keyfactor/packages/keyfactor-packages.yml
  title: ''
  type: Packages
  url: packages/keyfactor-packages.yml
- group: build
  href: https://artifacts.apis.io/keyfactor/packages/keyfactor-packages.yml
  title: ''
  type: SDKs
  url: packages/keyfactor-packages.yml
- group: build
  href: https://artifacts.apis.io/keyfactor/cli/keyfactor-cli.yml
  title: ''
  type: CLI
  url: cli/keyfactor-cli.yml
- group: agent
  href: https://artifacts.apis.io/keyfactor/mcp/keyfactor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keyfactor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/keyfactor/llms/keyfactor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keyfactor-llms.txt
- group: auth
  href: https://artifacts.apis.io/keyfactor/authentication/keyfactor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keyfactor-authentication.yml
- group: design
  href: https://artifacts.apis.io/keyfactor/conformance/keyfactor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keyfactor-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.keyfactor.com/
- group: auth
  href: https://artifacts.apis.io/keyfactor/security/keyfactor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyfactor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keyfactor/security/keyfactor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keyfactor-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.keyfactor.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.keyfactor.com/
- group: other
  href: https://artifacts.apis.io/keyfactor/privacy/keyfactor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keyfactor-privacy-policy.yml
created: '2026-07-17'
description: Keyfactor is a machine-identity and PKI (public key infrastructure) company that provides a control plane for digital trust — helping organizations discover, issue, automate, and govern cryptographic keys and certificates across enterprise, cloud, DevOps, and IoT environments. Its core products are Keyfactor Command (certificate lifecycle automation at scale), EJBCA Enterprise (modern, quantum-ready PKI and certificate authority), SignServer / Signum (code signing and verification), Cloud PKI-as-a-Service, and cryptographic discovery and inventory. Keyfactor Command and EJBCA expose REST APIs (self-hosted or cloud, per customer) with official Go, .NET, and CLI clients, and an experimental MCP server for agentic-AI integration. Keyfactor is trusted by roughly 40% of the Fortune 500 and is backed by Insight Partners.
image: https://www.keyfactor.com/wp-content/uploads/keyfactor-logo-dark.svg
layout: provider
mcp_servers:
- description: Experimental preview MCP (Model Context Protocol) server that enables agentic-AI integration with Keyfactor Command. Built on the Keyfactor Analytics & AI team's Python SDK. Published under the keyfac
  name: Keyfactor MCP Server
  slug: command-mcp
modified: '2026-07-19'
name: Keyfactor
nav: Providers
network: true
overview: 'Keyfactor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, PKI, Machine Identity, and Certificate Lifecycle.


  Keyfactor''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, CLI, authentication, and 15 more developer resources.'
random_paper: 8
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 29.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 55.0
    operational_transparency: 14.3
  previous_composite: 32.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: cmmc
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keyfactor/keyfactor-2026-07-25T223653.png
security:
- kind: authentication
  name: Keyfactor Authentication
  slug: keyfactor-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Keyfactor Domain Security
  slug: keyfactor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keyfactor Vulnerability Disclosure
  slug: keyfactor-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Keyfactor Trust Center
  slug: keyfactor-trust-center
  summary_line: ISO/IEC 27001, SOC 2, SOC 3, Common Criteria, FedRAMP (Class C), CMMC, EU-US Data Privacy Framework, ISO 9001:2015, ISO 14001:2015, VPAT (accessibility)
slug: keyfactor
tags:
- Company
- Cybersecurity
- PKI
- Machine Identity
- Certificate Lifecycle
- Code Signing
- Cryptography
- Digital Trust
- Security
website: https://www.keyfactor.com/
---
