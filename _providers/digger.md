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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for OpenComputer — create and manage persistent cloud sandbox VMs, run commands and files inside them, checkpoint/fork, expose preview URLs, run durable agent sessions, and register signed we
  name: OpenComputer API
  slug: opencomputer-api
artifact_total: 4
asyncapis:
- description: ''
  name: Digger Opencomputer Webhooks
  slug: digger-opencomputer-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://digger.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opencomputer.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opencomputer.dev/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opentaco.dev/onboarding/account-setup
- group: company
  title: ''
  type: Blog
  url: https://opencomputer.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://opencomputer.dev/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.opencomputer.dev/
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/diggertalk/shared_invite/zt-1tocl4w0x-E3RkpPiK7zQkehl8O78g8Q
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/diggerhq
- group: auth
  href: https://artifacts.apis.io/digger/authentication/digger-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digger-authentication.yml
- group: build
  href: https://artifacts.apis.io/digger/packages/digger-packages.yml
  title: ''
  type: Packages
  url: packages/digger-packages.yml
- group: build
  href: https://artifacts.apis.io/digger/packages/digger-packages.yml
  title: ''
  type: SDKs
  url: packages/digger-packages.yml
- group: build
  href: https://artifacts.apis.io/digger/cli/digger-cli.yml
  title: ''
  type: CLI
  url: cli/digger-cli.yml
- group: agent
  href: https://artifacts.apis.io/digger/llms/digger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digger-llms.txt
- group: design
  href: https://artifacts.apis.io/digger/conventions/digger-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digger-conventions.yml
- group: design
  href: https://artifacts.apis.io/digger/errors/digger-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digger-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digger/asyncapi/digger-opencomputer-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/digger-opencomputer-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/digger/changelog/digger-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/digger-changelog.yml
- group: design
  href: https://artifacts.apis.io/digger/conformance/digger-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digger-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.opentaco.dev/ce/features/fips-140
- group: auth
  href: https://artifacts.apis.io/digger/security/digger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digger-domain-security.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diggerhq/oc-flue-slack-pr-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diggerhq/shipslides
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diggerhq/oc-flue-starter
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diggerhq/question-finder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/diggerhq/gmail-triage
created: '2026-07-17'
description: 'Digger (diggerhq), backed by Initialized Capital, builds developer infrastructure across two open-source-rooted product lines. OpenTaco (formerly the Digger CE project) is an Infrastructure-as-Code orchestration and Terraform/OpenTofu state-management platform that runs plan/apply inside your existing CI pipeline, with PR automation, PR-level locks, drift detection and remediation, RBAC via Open Policy Agent, and FIPS 140 support; it is self-hostable via Docker Compose, Railway, and Kubernetes. OpenComputer is the company''s flagship agent-infrastructure product: persistent, long-running cloud VMs for AI agents — real Linux machines that hibernate when idle and wake in seconds, with checkpoints, preview URLs, per-tenant package control, a REST API, TypeScript and Python SDKs, the oc CLI, durable agent sessions, and signed, retriable webhooks for sandbox lifecycle events.'
image: https://opencomputer.dev/social-preview.png
layout: provider
modified: '2026-07-18'
name: Digger
nav: Providers
network: true
overview: 'Digger is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Cloud Sandbox, Compute, and Infrastructure as Code.


  The Digger catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Digger''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 19 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 37.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.1
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 37.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digger/digger-2026-07-25T212000.png
security:
- kind: authentication
  name: Digger Authentication
  slug: digger-authentication
  summary_line: apiKey/http/oauth2 · 6 schemes
- kind: domain-security
  name: Digger Domain Security
  slug: digger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digger
tags:
- Company
- AI Agents
- Cloud Sandbox
- Compute
- Infrastructure as Code
- Terraform
- OpenTofu
- Developer Tools
- Webhook
- Open Source
- SDK
- CLI
website: https://digger.dev/
---
