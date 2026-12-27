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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: REST API surface behind HUMAN's Applications Protection products (Account Defender, Bot Defender, Credential Intelligence, Code Defender / PCI DSS). Manage custom rules, custom lists, account informat
  name: Applications Protection API
  slug: applications-protection-api
- description: Advertising Protection pre-bid API — HTTP lookup and health-check endpoints returning real-time invalid-traffic (IVT) predictions on bid requests so buyers can filter fraud before impressions are serv
  name: MediaGuard API
  slug: mediaguard-api
- description: Advertising Protection reporting API — download generated report files that mirror the HUMAN dashboard reporting for MediaGuard, FraudSensor, Click Defense and Page Intelligence.
  name: Reporting API
  slug: reporting-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.humansecurity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.humansecurity.com/home
- group: docs
  title: ''
  type: Documentation
  url: https://docs.humansecurity.com/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.humansecurity.com/applications/reference/about-the-applications-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.humansecurity.com/applications/reference/getting-started
- group: auth
  href: https://artifacts.apis.io/perimeterx/authentication/perimeterx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perimeterx-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://console.humansecurity.com/
- group: start
  title: ''
  type: Login
  url: https://console.humansecurity.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.humansecurity.com/applications/reference/about-the-applications-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/humansecurity
- group: operate
  title: ''
  type: StatusPage
  url: https://status.humansecurity.com/
- group: auth
  href: https://artifacts.apis.io/perimeterx/security/perimeterx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/perimeterx-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.humansecurity.com/
- group: agent
  href: https://artifacts.apis.io/perimeterx/llms/perimeterx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perimeterx-llms.txt
- group: agent
  href: https://artifacts.apis.io/perimeterx/well-known/perimeterx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perimeterx-well-known.yml
- group: auth
  href: https://artifacts.apis.io/perimeterx/well-known/perimeterx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perimeterx-security.txt
- group: build
  href: https://artifacts.apis.io/perimeterx/packages/perimeterx-packages.yml
  title: ''
  type: Packages
  url: packages/perimeterx-packages.yml
- group: build
  href: https://artifacts.apis.io/perimeterx/packages/perimeterx-packages.yml
  title: ''
  type: SDKs
  url: packages/perimeterx-packages.yml
- group: agent
  href: https://artifacts.apis.io/perimeterx/mcp/perimeterx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perimeterx-mcp.yml
- group: design
  href: https://artifacts.apis.io/perimeterx/conventions/perimeterx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/perimeterx-conventions.yml
- group: design
  href: https://artifacts.apis.io/perimeterx/conformance/perimeterx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perimeterx-conformance.yml
- group: design
  href: https://artifacts.apis.io/perimeterx/lifecycle/perimeterx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perimeterx-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/perimeterx/security/perimeterx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perimeterx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/perimeterx/security/perimeterx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perimeterx-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.humansecurity.com/.well-known/security.txt
- group: other
  href: https://artifacts.apis.io/perimeterx/compliance/perimeterx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/perimeterx-compliance.yml
created: '2026-07-17'
description: PerimeterX was a bot mitigation and application security company that in 2022 merged with White Ops to form HUMAN Security; the PerimeterX products (Bot Defender, Account Defender, Credential Intelligence, Code Defender) now ship under HUMAN's Applications Protection line, consolidated into the Sightline Cyberfraud Defense platform plus the newer AgenticTrust offering for monitoring and mitigating AI agents. HUMAN also runs an Advertising Protection line (MediaGuard, FraudSensor, Page Intelligence, Ad Click Defense, Malvertising Defense) for ad-fraud and invalid-traffic detection. Developers integrate via lightweight server-side and edge "Enforcer" SDKs, mobile SDKs, and REST APIs authenticated with Bearer server tokens, and can drive the platform from AI agents through HUMAN's official Model Context Protocol (MCP) server.
image: https://raw.githubusercontent.com/HumanSecurity/human-mcp-server/main/.images/logo.png
layout: provider
mcp_servers:
- description: ''
  name: PerimeterX (HUMAN Security) MCP Server
  slug: perimeterx-mcp-yml
modified: '2026-07-20'
name: PerimeterX (HUMAN Security)
nav: Providers
network: true
overview: 'PerimeterX (HUMAN Security) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Bot Mitigation, Application Security, and Fraud Prevention.


  PerimeterX (HUMAN Security)''s developer surface includes documentation, API reference, getting-started guide, authentication, signup flow, support, and 20 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 26.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.92
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 27.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perimeterx/perimeterx-2026-09-02T151053.png
security:
- kind: authentication
  name: PerimeterX (HUMAN Security) Authentication
  slug: perimeterx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PerimeterX (HUMAN Security) Domain Security
  slug: perimeterx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PerimeterX (HUMAN Security) Vulnerability Disclosure
  slug: perimeterx-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PerimeterX (HUMAN Security) Trust Center
  slug: perimeterx-trust-center
  summary_line: trust center published
slug: perimeterx
tags:
- Company
- Security
- Bot Mitigation
- Application Security
- Fraud Prevention
- Ad Fraud
- Account Takeover
- AI Agents
- Cybersecurity
website: https://www.humansecurity.com/
---
