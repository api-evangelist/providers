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
    auth_clarity: served
    cli: half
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
    mcp_server: false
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
  score: 16.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://natoma.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.natoma.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.natoma.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.natoma.ai/connect-to-ai/getting-started
- group: company
  title: ''
  type: Blog
  url: https://natoma.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://natoma.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://natoma.ai/book-a-demo
- group: operate
  title: ''
  type: Support
  url: https://docs.natoma.ai/support/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://natomalabs.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/natoma/security/natoma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/natoma-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://natoma.ai/trust
- group: agent
  href: https://artifacts.apis.io/natoma/llms/natoma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/natoma-llms.txt
- group: auth
  href: https://artifacts.apis.io/natoma/security/natoma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natoma-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://natoma.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://natoma.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/natomalabs
- group: agent
  href: https://artifacts.apis.io/natoma/mcp/natoma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/natoma-mcp.yml
- group: build
  href: https://artifacts.apis.io/natoma/packages/natoma-packages.yml
  title: ''
  type: Packages
  url: packages/natoma-packages.yml
- group: build
  href: https://artifacts.apis.io/natoma/cli/natoma-cli.yml
  title: ''
  type: CLI
  url: cli/natoma-cli.yml
- group: auth
  href: https://artifacts.apis.io/natoma/authentication/natoma-authentication.yml
  title: ''
  type: Authentication
  url: authentication/natoma-authentication.yml
- group: design
  href: https://artifacts.apis.io/natoma/conformance/natoma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/natoma-conformance.yml
- group: design
  href: https://artifacts.apis.io/natoma/data-model/natoma-data-model.yml
  title: ''
  type: DataModel
  url: data-model/natoma-data-model.yml
- group: design
  href: https://artifacts.apis.io/natoma/lifecycle/natoma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/natoma-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/natoma/well-known/natoma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/natoma-well-known.yml
created: '2026-07-17'
description: Natoma is an enterprise Model Context Protocol (MCP) platform that lets organizations securely connect AI agents and assistants (ChatGPT, Claude, Cursor, and internal agents) to company data and business tools. It provides one-click deployment of managed and remote MCP servers, a catalog of 100+ verified MCP server connectors with automatic authentication, centralized identity-aware access controls, role-based tool profiles, shadow-AI discovery, and audit trails with SIEM integration. Natoma is a cybersecurity company backed by Greylock, Index Ventures, and Norwest Venture Partners. It is SOC 2 certified and GDPR/CCPA compliant, with SSO/SCIM provisioning via Microsoft Entra and Okta and on-premises deployment options.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/natoma.png
layout: provider
mcp_servers:
- description: 'Natoma is an enterprise MCP platform: it hosts managed and remote Model Context Protocol servers and exposes a catalog of 100+ verified MCP server connectors that AI clients (ChatGPT, Claude, Cursor, '
  name: Natoma MCP Server
  slug: natoma
modified: '2026-07-20'
name: Natoma
nav: Providers
network: true
overview: 'Natoma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, MCP, AI Agents, and Identity.


  Natoma''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, CLI, and 17 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    base: 20.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.48
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.1
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 20.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/natoma/natoma-2026-08-07T184657.png
security:
- kind: authentication
  name: Natoma Authentication
  slug: natoma-authentication
  summary_line: oauth2/apiKey/saml2/scim · 4 schemes
- kind: domain-security
  name: Natoma Domain Security
  slug: natoma-domain-security
  summary_line: TLSv1.3
- kind: trust-center
  name: Natoma Trust Center
  slug: natoma-trust-center
  summary_line: SOC 2
slug: natoma
tags:
- Company
- Cybersecurity
- MCP
- AI Agents
- Identity
- Identity and Access Management
- Governance
- Security
website: https://natoma.ai/
---
