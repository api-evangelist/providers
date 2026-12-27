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
  - rate-limits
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The Adaptive Client API is a sixteen-operation REST API under /api/v3/client that exposes an Adaptive workspace to external systems: list users, resources, endpoints, authorizations, scripts and teams'
  name: Adaptive Client API
  slug: adaptive-automation-technologies-client-api
- description: Adaptive ships a built-in Model Context Protocol server that lets AI agents — Claude, Cursor, VS Code and other MCP clients — work with an Adaptive workspace. Interactive clients connect to https://<w
  name: Adaptive MCP Server
  slug: adaptive-automation-technologies-mcp-server
artifact_total: 11
asyncapis:
- description: ''
  name: Adaptive Automation Technologies Webhooks
  slug: adaptive-automation-technologies-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/adaptive-automation-technologies/rate-limits/adaptive-automation-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adaptive-automation-technologies-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://adaptive.live/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.adaptive.live/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.adaptive.live/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.adaptive.live/developer-guide/adaptive-api
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.adaptive.live/install/cloud-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adaptive-scale
- group: company
  title: ''
  type: Blog
  url: https://adaptive.live/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://adaptive.live/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.adaptive.live/
- group: operate
  title: ''
  type: Support
  url: https://documentation.adaptive.live/overview/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adaptive.live/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adaptive.live/privacy-policy
- group: auth
  href: https://artifacts.apis.io/adaptive-automation-technologies/security/adaptive-automation-technologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adaptive-automation-technologies-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/adaptive-automation-technologies/llms/adaptive-automation-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaptive-automation-technologies-llms.txt
- group: build
  href: https://artifacts.apis.io/adaptive-automation-technologies/packages/adaptive-automation-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/adaptive-automation-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/adaptive-automation-technologies/packages/adaptive-automation-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/adaptive-automation-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/adaptive-automation-technologies/cli/adaptive-automation-technologies-cli.yml
  title: ''
  type: CLI
  url: cli/adaptive-automation-technologies-cli.yml
- group: operate
  href: https://artifacts.apis.io/adaptive-automation-technologies/changelog/adaptive-automation-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adaptive-automation-technologies-changelog.yml
- group: design
  href: https://artifacts.apis.io/adaptive-automation-technologies/lifecycle/adaptive-automation-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adaptive-automation-technologies-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adaptive-automation-technologies/conformance/adaptive-automation-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adaptive-automation-technologies-conformance.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-automation-technologies/conformance/adaptive-automation-technologies-conformance.yml
  title: ''
  type: Compliance
  url: conformance/adaptive-automation-technologies-conformance.yml
- group: design
  href: https://artifacts.apis.io/adaptive-automation-technologies/asyncapi/adaptive-automation-technologies-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adaptive-automation-technologies-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/adaptive-automation-technologies/plans/adaptive-automation-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adaptive-automation-technologies-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-automation-technologies/security/adaptive-automation-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptive-automation-technologies-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/adaptive-automation-technologies/terms/adaptive-automation-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adaptive-automation-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adaptive-automation-technologies/privacy/adaptive-automation-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adaptive-automation-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adaptive-automation-technologies/compliance/adaptive-automation-technologies-compliance.yml
  title: ''
  type: Attestations
  url: compliance/adaptive-automation-technologies-compliance.yml
- group: other
  href: https://artifacts.apis.io/adaptive-automation-technologies/eligibility/adaptive-automation-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adaptive-automation-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adaptive-automation-technologies/data-license/adaptive-automation-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adaptive-automation-technologies-data-license.yml
created: '2026-09-07'
description: 'Adaptive Automation Technologies, Inc. — trading as Adaptive (adaptive.live) — builds a privileged access management and data security platform that brokers credential-less, fully audited access to databases, Kubernetes clusters, virtual machines, cloud accounts, network appliances and internal web services for both human operators and autonomous AI agents. The platform is sold as three surfaces: Bastion/Stratos (just-in-time infrastructure and browser access with SSO and MFA), Exo (a secure agent harness with a tools/MCP registry, scoped networking and guardrails), and a shared trust layer covering authorization, audit, data masking, database activity monitoring, discovery and classification, and compliance reporting. Adaptive exposes a documented sixteen-operation REST Client API at /api/v3/client, a built-in remote MCP server secured by OAuth with RFC 7591 dynamic client registration, a cross-platform CLI, and first-party Terraform and Pulumi providers. It runs as managed
  cloud on app.adaptive.live or self-hosted on Kubernetes, Docker or an air-gapped VM.'
finops:
- has_sources: true
  method: derived
  name: Adaptive Automation Technologies Finops
  primary_unit: ''
  service_category: ''
  slug: adaptive-automation-technologies-finops
  template: true
image: https://adaptive.live/og/adaptive.png
layout: provider
mcp_servers:
- description: Adaptive ships a first-party, built-in remote MCP server as part of the platform — it is not a separate download. Every Adaptive deployment (managed cloud or self-hosted) exposes it on its own workspa
  name: Adaptive Automation Technologies MCP Server
  slug: adaptive-automation-technologies-mcp-yml
modified: '2026-09-07'
name: Adaptive Automation Technologies
nav: Providers
network: true
overview: 'Adaptive Automation Technologies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Privileged Access Management, Identity and Access Management, and Data Security.


  The Adaptive Automation Technologies catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Adaptive Automation Technologies'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 23 more developer resources.'
plans:
- name: Adaptive Automation Technologies Plans Pricing
  plan_count: 0
  slug: adaptive-automation-technologies-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Adaptive Automation Technologies Rate Limits
  slug: adaptive-automation-technologies-rate-limits
scopes:
- name: Adaptive Automation Technologies Scopes
  scope_count: 10
  slug: adaptive-automation-technologies-scopes
  summary_line: 10 scopes
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 50.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.25
  coverage:
    artifact_dirs: 31
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 53.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adaptive-automation-technologies/adaptive-automation-technologies-2026-10-11T092735.png
security:
- kind: authentication
  name: Adaptive Automation Technologies Authentication
  slug: adaptive-automation-technologies-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Adaptive Automation Technologies Domain Security
  slug: adaptive-automation-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Adaptive Automation Technologies Trust Center
  slug: adaptive-automation-technologies-trust-center
  summary_line: SOC 2 Type II
slug: adaptive-automation-technologies
tags:
- Company
- Security
- Privileged Access Management
- Identity and Access Management
- Data Security
- Agents
- MCP
- Infrastructure
- Database
- Kubernetes
- Compliance
- Audit
website: https://adaptive.live/
---
