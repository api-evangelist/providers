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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public GraphQL API for the Cato Management Application (CMA): site and account provisioning, policy configuration, network/security analytics, entity lookup, and event streaming. Single GraphQL endpoi'
  name: Cato GraphQL API
  slug: cato-graphql-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.catonetworks.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.catonetworks.com/documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://api.catonetworks.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://api.catonetworks.com/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.catonetworks.com/documentation/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/catonetworks
- group: company
  title: ''
  type: Blog
  url: https://www.catonetworks.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.catonetworks.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.catonetworks.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.catonetworks.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.catonetworks.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/cato-networks/authentication/cato-networks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cato-networks-authentication.yml
- group: build
  href: https://artifacts.apis.io/cato-networks/packages/cato-networks-packages.yml
  title: ''
  type: Packages
  url: packages/cato-networks-packages.yml
- group: build
  href: https://artifacts.apis.io/cato-networks/packages/cato-networks-packages.yml
  title: ''
  type: SDKs
  url: packages/cato-networks-packages.yml
- group: build
  href: https://artifacts.apis.io/cato-networks/cli/cato-networks-cli.yml
  title: ''
  type: CLI
  url: cli/cato-networks-cli.yml
- group: agent
  href: https://artifacts.apis.io/cato-networks/mcp/cato-networks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cato-networks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cato-networks/llms/cato-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cato-networks-llms.txt
- group: agent
  href: https://artifacts.apis.io/cato-networks/well-known/cato-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cato-networks-well-known.yml
- group: design
  href: https://artifacts.apis.io/cato-networks/conventions/cato-networks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cato-networks-conventions.yml
- group: design
  href: https://artifacts.apis.io/cato-networks/lifecycle/cato-networks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cato-networks-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cato-networks/lifecycle/cato-networks-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cato-networks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cato-networks/conformance/cato-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cato-networks-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.catonetworks.com/
- group: auth
  href: https://artifacts.apis.io/cato-networks/security/cato-networks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cato-networks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cato-networks/security/cato-networks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cato-networks-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.catonetworks.com/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/cato-networks/security/cato-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cato-networks-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cato-networks/compliance/cato-networks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cato-networks-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/catonetworks/terraform-provider-cato
created: '2026-07-17'
description: Cato Networks is the SASE (Secure Access Service Edge) pioneer, delivering networking and security as a single global cloud platform that converges SD-WAN, a global private backbone, and a full cloud security stack — FWaaS, Secure Web Gateway, CASB, DLP, ZTNA/SDP, IPS, anti-malware, Remote Browser Isolation, and XDR. Cato exposes a public GraphQL API (api/v1/graphql2) for programmatic management, analytics, and event streaming of the Cato Management Application (CMA), authenticated with an API key sent in the x-api-key header. The official developer surface includes a Python CLI (catocli), a Go SDK (cato-go-sdk), a Terraform provider (catonetworks/cato), a local Model Context Protocol server (cato-mcp-server), and a web-based API explorer.
image: https://avatars.githubusercontent.com/u/182921385
layout: provider
mcp_servers:
- description: Local Model Context Protocol (MCP) server for Cato Networks' public GraphQL API (Cato Management Application / CMA).
  name: Cato Networks MCP Server
  slug: cato-mcp-server
modified: '2026-07-18'
name: Cato Networks
nav: Providers
network: true
overview: 'Cato Networks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, SASE, SSE, and Networking.


  Cato Networks'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, CLI, and 22 more developer resources.'
random_paper: 1
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 29.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.6
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 71.4
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 30.6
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
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cato-networks/cato-networks-2026-07-25T204914.png
security:
- kind: authentication
  name: Cato Networks Authentication
  slug: cato-networks-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cato Networks Domain Security
  slug: cato-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cato Networks Vulnerability Disclosure
  slug: cato-networks-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Cato Networks Trust Center
  slug: cato-networks-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS, HIPAA, GDPR, CSA STAR
slug: cato-networks
tags:
- Company
- Cybersecurity
- SASE
- SSE
- Networking
- Security
- SD-WAN
- Zero Trust
- GraphQL
website: https://www.catonetworks.com
---
