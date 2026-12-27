---
access_model:
  confidence: medium
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Application Policy Infrastructure Controller REST API is the single programmatic interface into the ACI Management Information Tree. GET, POST and DELETE against /api/mo/<distinguished-name>.json '
  name: Cisco APIC REST API
  slug: cisco-apic-rest-api
artifact_total: 13
asyncapis:
- description: ''
  name: Cisco Aci Event Subscriptions
  slug: cisco-aci-event-subscriptions
common:
- group: commercial
  href: https://artifacts.apis.io/cisco-aci/finops/cisco-aci-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-aci-finops.yml
- group: other
  href: https://artifacts.apis.io/cisco-aci/hosts/cisco-aci-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-aci-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-aci/vendors/cisco-aci-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-aci-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/site/us/en/products/networking/cloud-networking/application-centric-infrastructure/index.html
- group: auth
  href: https://artifacts.apis.io/cisco-aci/security/cisco-aci-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-aci-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-aci/security/cisco-aci-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-aci-domain-security.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/site/aci/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/all/apic-rest-api-configuration-guide/cisco-apic-rest-api-configuration-guide-42x-and-later.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/site/apic-mim-ref-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/aci/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.cisco.com/c/en/us/support/index.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/aci
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/cisco-dcn-marketing-enablement/cisco-aci-public/overview
- group: other
  title: ''
  type: Ansible
  url: https://github.com/CiscoDevNet/ansible-aci
- group: other
  title: ''
  type: Terraform
  url: https://registry.terraform.io/providers/CiscoDevNet/aci/latest
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/CiscoDevNet/mcp_server_cisco_aci_community
- group: agent
  href: https://artifacts.apis.io/cisco-aci/mcp/cisco-aci-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cisco-aci-mcp.yml
- group: build
  href: https://artifacts.apis.io/cisco-aci/mcp/cisco-aci-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cisco-aci-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/cisco-aci/packages/cisco-aci-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-aci-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-aci/packages/cisco-aci-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-aci-packages.yml
- group: agent
  href: https://artifacts.apis.io/cisco-aci/well-known/cisco-aci-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-aci-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-aci/well-known/cisco-aci-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-aci-security.txt
- group: agent
  href: https://artifacts.apis.io/cisco-aci/llms/cisco-aci-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-aci-llms.txt
- group: auth
  href: https://artifacts.apis.io/cisco-aci/authentication/cisco-aci-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-aci-authentication.yml
- group: design
  href: https://artifacts.apis.io/cisco-aci/conventions/cisco-aci-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-aci-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco-aci/conventions/cisco-aci-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cisco-aci-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco-aci/errors/cisco-aci-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-aci-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/cisco-aci/rate-limits/cisco-aci-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-aci-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-aci/plans/cisco-aci-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-aci-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cisco-aci/lifecycle/cisco-aci-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-aci-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco-aci/lifecycle/cisco-aci-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cisco-aci-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco-aci/changelog/cisco-aci-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-aci-changelog.yml
- group: build
  href: https://artifacts.apis.io/cisco-aci/cli/cisco-aci-cli.yml
  title: ''
  type: CLI
  url: cli/cisco-aci-cli.yml
- group: start
  href: https://artifacts.apis.io/cisco-aci/sandbox/cisco-aci-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-aci-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cisco-aci/data-model/cisco-aci-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-aci-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-aci/asyncapi/cisco-aci-event-subscriptions.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-aci-event-subscriptions.yml
- group: design
  href: https://artifacts.apis.io/cisco-aci/conformance/cisco-aci-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-aci-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cisco-aci/security/cisco-aci-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cisco-aci-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-aci/security/cisco-aci-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-aci-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cisco-aci/security/cisco-aci-trust-center.yml
  title: ''
  type: Compliance
  url: security/cisco-aci-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/cisco-aci/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-aci/terms/cisco-aci-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cisco-aci-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cisco-aci/privacy/cisco-aci-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-aci-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cisco-aci/eligibility/cisco-aci-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cisco-aci-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cisco-aci/ai-preferences/cisco-aci-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cisco-aci-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-aci/data-license/cisco-aci-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cisco-aci-data-license.yml
created: '2026-08-19'
description: 'Cisco Application Centric Infrastructure (ACI) is Cisco''s data-center SDN fabric, programmed through the Application Policy Infrastructure Controller (APIC) and its object model, the Management Information Tree (MIT). Every APIC GUI, CLI and SDK action is executed through one REST interface: HTTPS requests to /api/mo/<dn>.json and /api/class/<class>.json on the customer-operated controller, authenticated with a cookie-based aaaLogin session token and refreshed with aaaRefresh. The API is model-driven rather than OpenAPI-described — Cisco publishes an exhaustive object-model reference (the APIC Management Information Model Reference) plus a REST API configuration guide, a WebSocket (RFC 6455) event-subscription surface, an Ansible collection, a Terraform provider, a Python SDK (Cobra) and a public Postman workspace, but no anonymously fetchable OpenAPI, AsyncAPI or GraphQL contract.'
finops:
- has_sources: true
  method: derived
  name: Cisco ACI Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-aci-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco.png
layout: provider
mcp_servers:
- description: A stand-alone FastMCP server that sits between an MCP client and a customer's Cisco APIC controller, exposing ACI policy and fabric operations as MCP tools. It authenticates to the APIC with cookie-ba
  name: Community MCP Server for Cisco ACI
  slug: community-mcp-server-for-cisco-aci
modified: '2026-08-19'
name: Cisco ACI
nav: Providers
network: true
overview: 'Cisco ACI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SDN, Data Center, Networking, Fabric, and Automation.


  The Cisco ACI catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Cisco ACI''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, authentication, and 44 more developer resources.'
plans:
- name: Cisco ACI Plans Pricing
  plan_count: 0
  slug: cisco-aci-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Cisco ACI Rate Limits
  slug: cisco-aci-rate-limits
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 53.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.01
  coverage:
    artifact_dirs: 36
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 88.4
    discoverability: 71.7
    operational_transparency: 61.9
  previous_composite: 57.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/cisco-aci/cisco-aci-2026-09-02T145040.png
security:
- kind: authentication
  name: Cisco ACI Authentication
  slug: cisco-aci-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Cisco ACI Domain Security
  slug: cisco-aci-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cisco ACI Vulnerability Disclosure
  slug: cisco-aci-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cisco ACI Trust Center
  slug: cisco-aci-trust-center
  summary_line: Common Criteria EAL2+ (ALC_FLR.2) — Cisco N9000 Switch Series with ACI mode, APIC 6.1(2g) and NX-OS software-ACI 16.1(2g), Common Criteria EAL2 — Cisco N9000 Switch Series with ACI mode, APIC and Nexus 2000 Fabric Extenders (NSCIB-21-163806), FIPS 140 (certificate 4747) — APIC/ACI Controller running v6.1, FIPS 140 — N9000 APIC/ACI Controller running v6.0
skill_count: 3
skills:
- name: cisco-aci-agents
  slug: cisco-aci-AGENTS
  url: https://artifacts.apis.io/cisco-aci/skills/cisco-aci-AGENTS.md
- name: cisco-aci-provision-three-tier-application
  slug: cisco-aci-provision-three-tier-application
  url: https://artifacts.apis.io/cisco-aci/skills/cisco-aci-provision-three-tier-application.md
- name: cisco-aci-triage-fabric-faults
  slug: cisco-aci-triage-fabric-faults
  url: https://artifacts.apis.io/cisco-aci/skills/cisco-aci-triage-fabric-faults.md
slug: cisco-aci
tags:
- SDN
- Data Center
- Networking
- Fabric
- Automation
- Enterprise
- Network Automation
- Infrastructure
- Controller
- REST API
website: https://www.cisco.com/site/us/en/products/networking/cloud-networking/application-centric-infrastructure/index.html
---
