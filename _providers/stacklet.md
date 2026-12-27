---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Stacklet Platform GraphQL API is the control plane for the governance platform: cloud accounts and account groups, policies and policy collections, bindings (the deployment of a policy collection '
  name: Stacklet Platform API
  slug: stacklet-platform-api
- description: 'An open-source Model Context Protocol server, published by Stacklet and distributed on PyPI as stacklet-mcp, that grants an LLM three toolsets against a Stacklet deployment: AssetDB SQL queries (ad ho'
  name: Stacklet MCP Server
  slug: stacklet-mcp-server
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://stacklet.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://registry.terraform.io/providers/stacklet/stacklet/latest/docs
- group: company
  title: ''
  type: Blog
  url: https://stacklet.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://stacklet.ai/feed/
- group: operate
  title: ''
  type: Support
  url: https://stacklet.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stacklet.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stacklet.ai/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stacklet
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/stacklet/mcp-server
- group: agent
  href: https://artifacts.apis.io/stacklet/mcp/stacklet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stacklet-mcp.yml
- group: build
  href: https://artifacts.apis.io/stacklet/packages/stacklet-packages.yml
  title: ''
  type: Packages
  url: packages/stacklet-packages.yml
- group: build
  href: https://artifacts.apis.io/stacklet/packages/stacklet-packages.yml
  title: ''
  type: SDKs
  url: packages/stacklet-packages.yml
- group: build
  href: https://artifacts.apis.io/stacklet/cli/stacklet-cli.yml
  title: ''
  type: CLI
  url: cli/stacklet-cli.yml
- group: auth
  href: https://artifacts.apis.io/stacklet/authentication/stacklet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stacklet-authentication.yml
- group: design
  href: https://artifacts.apis.io/stacklet/conventions/stacklet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stacklet-conventions.yml
- group: design
  href: https://artifacts.apis.io/stacklet/data-model/stacklet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stacklet-data-model.yml
- group: operate
  href: https://artifacts.apis.io/stacklet/changelog/stacklet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stacklet-changelog.yml
- group: design
  href: https://artifacts.apis.io/stacklet/lifecycle/stacklet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stacklet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stacklet/conformance/stacklet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stacklet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stacklet/llms/stacklet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stacklet-llms.txt
- group: commercial
  href: https://artifacts.apis.io/stacklet/plans/stacklet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stacklet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stacklet/rate-limits/stacklet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stacklet-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/stacklet/security/stacklet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stacklet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/stacklet/terms/stacklet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stacklet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stacklet/privacy/stacklet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stacklet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stacklet/eligibility/stacklet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stacklet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stacklet/ai-preferences/stacklet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stacklet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stacklet/data-license/stacklet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stacklet-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stacklet/agent-skills
created: '2026-08-29'
description: Stacklet is a cloud governance company founded by the creators of Cloud Custodian, the open-source rules engine it stewards. Its Governance-as-Code platform runs Cloud Custodian policies as a managed service across AWS, Azure and GCP and adds AssetDB, a SQL-queryable warehouse of cloud resources, costs, tags and relationships; IaC governance for shift-left policy scanning; and the Jun0 agentic layer. The platform is driven by a per-customer GraphQL API served at https://api.<instance>.stacklet.io, a first-party Python CLI (stacklet-admin), an official Terraform provider, and an open-source Model Context Protocol server that exposes AssetDB SQL, Platform GraphQL and documentation tools to AI agents. The company operates its marketing surface at stacklet.ai, to which stacklet.io redirects.
image: https://stacklet.ai/wp-content/uploads/2024/09/Social-Share-1.jpg
layout: provider
mcp_servers:
- description: 'Official open-source MCP server published by Stacklet that exposes a Stacklet deployment to an LLM through three toolsets: AssetDB SQL, Platform GraphQL, and deployment documentation.'
  name: Stacklet MCP Server
  slug: stacklet-mcp-server
modified: '2026-08-29'
name: Stacklet
nav: Providers
network: true
overview: 'Stacklet is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Governance, Cloud Custodian, Policy as Code, and FinOps.


  Stacklet''s developer surface includes documentation, engineering blog, support, CLI, authentication, changelog, and 23 more developer resources.'
plans:
- name: Stacklet Plans Pricing
  plan_count: 0
  slug: stacklet-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Stacklet Rate Limits
  slug: stacklet-rate-limits
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.48
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 65.0
    operational_transparency: 19.0
  previous_composite: 26.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stacklet/stacklet-2026-09-02T160730.png
security:
- kind: authentication
  name: Stacklet Authentication
  slug: stacklet-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Stacklet Domain Security
  slug: stacklet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stacklet
tags:
- Company
- Cloud Governance
- Cloud Custodian
- Policy as Code
- FinOps
- Cloud Security
- Compliance
- Infrastructure as Code
- Terraform
- GraphQL
- MCP
- Amazon Web Services
- Microsoft Azure
- Google Cloud
- Agents
website: https://stacklet.ai/
---
