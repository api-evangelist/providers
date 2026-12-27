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
    cli: quarter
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
  score: 5.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://diagrid.io
- group: start
  title: ''
  type: Portal
  url: https://catalyst.diagrid.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.diagrid.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.diagrid.io/references
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.diagrid.io/getting-started/quickstarts/
- group: company
  title: ''
  type: Blog
  url: https://www.diagrid.io/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/diagridio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.diagrid.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://catalyst.diagrid.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.diagrid.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diagrid.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/pBSZ9wRFae
- group: operate
  title: ''
  type: StatusPage
  url: https://status.diagrid.io/
- group: agent
  href: https://artifacts.apis.io/diagrid/llms/diagrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diagrid-llms.txt
- group: build
  href: https://artifacts.apis.io/diagrid/packages/diagrid-packages.yml
  title: ''
  type: Packages
  url: packages/diagrid-packages.yml
- group: build
  href: https://artifacts.apis.io/diagrid/packages/diagrid-packages.yml
  title: ''
  type: SDKs
  url: packages/diagrid-packages.yml
- group: build
  href: https://artifacts.apis.io/diagrid/cli/diagrid-cli.yml
  title: ''
  type: CLI
  url: cli/diagrid-cli.yml
- group: auth
  href: https://artifacts.apis.io/diagrid/authentication/diagrid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/diagrid-authentication.yml
- group: design
  href: https://artifacts.apis.io/diagrid/conventions/diagrid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/diagrid-conventions.yml
- group: design
  href: https://artifacts.apis.io/diagrid/lifecycle/diagrid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/diagrid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/diagrid/conformance/diagrid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/diagrid-conformance.yml
- group: auth
  href: https://artifacts.apis.io/diagrid/security/diagrid-trust-center.yml
  title: ''
  type: Compliance
  url: security/diagrid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/diagrid/security/diagrid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/diagrid-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/diagrid/security/diagrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diagrid-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/diagrid/terms/diagrid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diagrid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diagrid/privacy/diagrid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diagrid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/diagrid/compliance/diagrid-compliance.yml
  title: ''
  type: Attestations
  url: compliance/diagrid-compliance.yml
- group: other
  href: https://artifacts.apis.io/diagrid/eligibility/diagrid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diagrid-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/diagrid/data-license/diagrid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/diagrid-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diagridio/diagrid-ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diagridio/dotnet-ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diagridio/catalyst-quickstarts
created: '2026-07-17'
description: Diagrid is the execution layer for production AI, built by the creators of the open source Dapr and KEDA projects. Its managed platform, Diagrid Catalyst, gives AI agents, workflows, and MCP servers durable execution (applications resume from the last completed step after crashes or outages) and verifiable execution (every step is cryptographically signed into a tamper-evident audit log). Catalyst exposes the Dapr APIs — service invocation, publish/subscribe, state management, workflows, and conversation/LLM calls — as a serverless, fully managed service with SPIFFE-based workload identity, mutual TLS, and declarative access policies. Diagrid Conductor is a companion product for operating and managing Dapr and KEDA across Kubernetes clusters. The platform is delivered as a free Catalyst Cloud tier and a self-hosted Catalyst Enterprise offering, is SOC 2 Type II certified, and is driven through a rich diagrid CLI, per-language SDKs, and a Terraform provider.
image: https://www.diagrid.io/favicon.ico
layout: provider
modified: '2026-07-18'
name: Diagrid
nav: Providers
network: true
overview: 'Diagrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, AI Agents, Durable Execution, and Workflows.


  Diagrid''s developer surface includes developer portal, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 25 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 36.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 78.4
    discoverability: 55.4
    operational_transparency: 16.7
  previous_composite: 38.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diagrid/diagrid-2026-07-25T211904.png
security:
- kind: authentication
  name: Diagrid Authentication
  slug: diagrid-authentication
  summary_line: apiKey/http/oauth2/mutualTLS · 5 schemes
- kind: domain-security
  name: Diagrid Domain Security
  slug: diagrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Diagrid Trust Center
  slug: diagrid-trust-center
  summary_line: SOC 2 Type II
slug: diagrid
tags:
- Company
- Developer Tools
- AI Agents
- Durable Execution
- Workflows
- Dapr
- MCP
- Microservices
- Cloud-Native
- Distributed Systems
website: https://diagrid.io
---
