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
    agent_skills: partial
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
  score: 6.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://duplocloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.duplocloud.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.duplocloud.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.duplocloud.com/docs/introduction/readme
- group: company
  title: ''
  type: Blog
  url: https://duplocloud.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://duplocloud.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://duplocloud.com/request-a-demo
- group: operate
  title: ''
  type: Support
  url: mailto:support@duplocloud.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://duplocloud.com/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/duplocloud
- group: auth
  href: https://artifacts.apis.io/duplo-cloud/authentication/duplo-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duplo-cloud-authentication.yml
- group: build
  href: https://artifacts.apis.io/duplo-cloud/packages/duplo-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/duplo-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/duplo-cloud/packages/duplo-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/duplo-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/duplo-cloud/cli/duplo-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/duplo-cloud-cli.yml
- group: agent
  href: https://artifacts.apis.io/duplo-cloud/mcp/duplo-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/duplo-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/duplo-cloud/llms/duplo-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/duplo-cloud-llms.txt
- group: operate
  href: https://artifacts.apis.io/duplo-cloud/changelog/duplo-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/duplo-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/duplo-cloud/conformance/duplo-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duplo-cloud-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://duplocloud.com/solutions/security-and-compliance/
- group: auth
  href: https://artifacts.apis.io/duplo-cloud/security/duplo-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/duplo-cloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/duplo-cloud/security/duplo-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duplo-cloud-domain-security.yml
- group: other
  href: https://artifacts.apis.io/duplo-cloud/privacy/duplo-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/duplo-cloud-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duplocloud/soc2_compliance_skill_repo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duplocloud/duplo-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/duplocloud/devkit
created: '2026-07-17'
description: DuploCloud is an AI-native DevOps platform that automates cloud infrastructure provisioning, security, and compliance across AWS, Azure, GCP, and Kubernetes. Its ARMOR agent runtime lets teams build and run AI DevOps agents that create tickets, manage workspaces, environments, and providers, while continuously enforcing SOC 2, HIPAA, PCI-DSS, NIST, ISO, HITRUST, and FedRAMP controls. Developers work with the platform through a web UI, a REST API, the duploctl CLI/Python SDK, Terraform and Pulumi providers, a Claude Code plugin, an official MCP server, and Slack/Teams. Backed by Mayfield.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duplo-cloud.png
layout: provider
mcp_servers:
- description: The DuploCloud MCP (Model Context Protocol) server exposes your DuploCloud HelpDesk as a set of tools that AI assistants can call directly to create tickets and manage workspaces, agents, skills, envi
  name: Duplo Cloud MCP Server
  slug: duplocloud
modified: '2026-07-18'
name: Duplo Cloud
nav: Providers
network: true
overview: 'Duplo Cloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DevOps, Cloud Infrastructure, Infrastructure as Code, and Security and Compliance.


  Duplo Cloud''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, authentication, and 18 more developer resources.'
random_paper: 8
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 33.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 71.4
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 34.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/duplo-cloud/duplo-cloud-2026-07-25T212513.png
security:
- kind: authentication
  name: Duplo Cloud Authentication
  slug: duplo-cloud-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Duplo Cloud Domain Security
  slug: duplo-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Duplo Cloud Trust Center
  slug: duplo-cloud-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: duplo-cloud
tags:
- Company
- DevOps
- Cloud Infrastructure
- Infrastructure as Code
- Security and Compliance
- AI Agents
- Kubernetes
- Automation
website: https://duplocloud.com
---
