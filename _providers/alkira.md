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
    agent_skills: documented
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
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API behind the Alkira Portal (Cloud Services Exchange). Manages tenant networks, segments, cloud and site connectors (AWS, Azure, GCP, OCI, and SD-WAN vendors), integrated network services, routi
  name: Alkira Portal API
  slug: alkira-portal-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://www.alkira.com/news/
- group: company
  title: ''
  type: Website
  url: https://www.alkira.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alkiranet
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alkira.com
- group: agent
  href: https://artifacts.apis.io/alkira/mcp/alkira-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alkira-mcp.yml
- group: build
  href: https://artifacts.apis.io/alkira/packages/alkira-packages.yml
  title: ''
  type: Packages
  url: packages/alkira-packages.yml
- group: build
  href: https://artifacts.apis.io/alkira/packages/alkira-packages.yml
  title: ''
  type: SDKs
  url: packages/alkira-packages.yml
- group: auth
  href: https://artifacts.apis.io/alkira/authentication/alkira-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alkira-authentication.yml
- group: design
  href: https://artifacts.apis.io/alkira/conventions/alkira-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alkira-conventions.yml
- group: design
  href: https://artifacts.apis.io/alkira/data-model/alkira-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alkira-data-model.yml
- group: design
  href: https://artifacts.apis.io/alkira/lifecycle/alkira-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alkira-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/alkira/lifecycle/alkira-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/alkira-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alkira/conformance/alkira-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alkira-conformance.yml
- group: operate
  href: https://artifacts.apis.io/alkira/changelog/alkira-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alkira-changelog.yml
- group: auth
  href: https://artifacts.apis.io/alkira/security/alkira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alkira-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alkira/llms/alkira-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alkira-llms.txt
- group: agent
  href: https://artifacts.apis.io/alkira/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Alkira delivers Network Infrastructure as a Service (NaaS) through its Cloud Services Exchange, letting enterprises build, deploy, and manage a global multi-cloud network from a unified portal without provisioning physical hardware. The platform connects clouds, sites, remote users, and SaaS through Cloud Exchange Points (CXPs) with built-in segmentation, routing, integrated firewall/security services (Palo Alto, Fortinet, Check Point, Cisco, Zscaler, Infoblox, F5), and full-stack visibility. Everything provisioned in the portal is driven by the Alkira Portal REST API and exposed as infrastructure-as-code via an official Terraform provider, a Go client library, and a published Model Context Protocol (MCP) server for AI agents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alkira.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 193 tools listed.
  name: Alkira MCP Server
  slug: mcp-alkira
modified: '2026-10-06'
name: Alkira
nav: Providers
network: true
overview: 'Alkira is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Networking, Cloud, and Multi-Cloud.


  Alkira''s developer surface includes engineering blog, authentication, changelog, and 14 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 17.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 71.7
    operational_transparency: 40.5
  previous_composite: 17.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alkira/alkira-2026-07-25T195633.png
security:
- kind: authentication
  name: Alkira Authentication
  slug: alkira-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Alkira Domain Security
  slug: alkira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Inventory multi-cloud connectors
  slug: alkira-multicloud-connector-inventory
  url: https://artifacts.apis.io/alkira/skills/alkira-multicloud-connector-inventory.md
- name: Check tenant network health
  slug: alkira-network-health-check
  url: https://artifacts.apis.io/alkira/skills/alkira-network-health-check.md
- name: Audit segmentation and traffic policy
  slug: alkira-segmentation-policy-audit
  url: https://artifacts.apis.io/alkira/skills/alkira-segmentation-policy-audit.md
slug: alkira
tags:
- Company
- Enterprise
- Networking
- Cloud
- Multi-Cloud
- Infrastructure
- Network as a Service
- SD-WAN
- Security
- Automation
website: https://www.alkira.com
---
