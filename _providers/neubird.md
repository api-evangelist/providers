---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The NeuBird production-operations API — projects, connections, investigation sessions, and root-cause analysis. Documented and driven through the official MCP server; authenticated with an Auth0-issue
  name: NeuBird API
  slug: neubird-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/neubird/plans/neubird-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neubird-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://neubird.ai/blog/feed.xml
- group: company
  title: ''
  type: Website
  url: https://neubird.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.neubird.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.neubird.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.neubird.ai/mcp/reference/tools/
- group: start
  title: ''
  type: Quickstart
  url: https://docs.neubird.ai/mcp/getting-started/installation/
- group: agent
  href: https://artifacts.apis.io/neubird/mcp/neubird-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/neubird-mcp.yml
- group: build
  href: https://artifacts.apis.io/neubird/packages/neubird-packages.yml
  title: ''
  type: Packages
  url: packages/neubird-packages.yml
- group: build
  href: https://artifacts.apis.io/neubird/packages/neubird-packages.yml
  title: ''
  type: SDKs
  url: packages/neubird-packages.yml
- group: agent
  href: https://artifacts.apis.io/neubird/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/neubird/llms/neubird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neubird-llms.txt
- group: auth
  href: https://artifacts.apis.io/neubird/authentication/neubird-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neubird-authentication.yml
- group: design
  href: https://artifacts.apis.io/neubird/conventions/neubird-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neubird-conventions.yml
- group: design
  href: https://artifacts.apis.io/neubird/conformance/neubird-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neubird-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.neubird.ai/
- group: auth
  href: https://artifacts.apis.io/neubird/security/neubird-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neubird-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/neubird/security/neubird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neubird-domain-security.yml
- group: start
  href: https://artifacts.apis.io/neubird/sandbox/neubird-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/neubird-sandbox.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neubirdai
- group: company
  title: ''
  type: Blog
  url: https://neubird.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://neubird.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.neubird.ai
- group: operate
  title: ''
  type: Support
  url: https://neubird.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neubird.ai/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neubird.ai/legal
- group: other
  href: https://artifacts.apis.io/neubird/compliance/neubird-compliance.yml
  title: ''
  type: Attestations
  url: compliance/neubird-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neubirdai/falconclaw-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/neubirdai/langfuse
created: '2026-07-17'
description: NeuBird AI is "The Production Operations Agent" — an autonomous AI SRE platform that investigates, triages, and resolves production incidents. It connects to an organization's existing observability and operations stack (Datadog, Splunk, CloudWatch, PagerDuty, ServiceNow, Slack, Kubernetes, AWS, Azure, OpenShift and 30+ other tools) and delivers evidence-backed root-cause analysis in under three minutes without human investigation for L1/L2 incidents. NeuBird exposes its capabilities to developers and AI assistants through an official Model Context Protocol (MCP) server (@neubirdai/mcp-server-neubird, 33 tools), the NeuBird API at api.neubird.ai (Auth0-issued JWT bearer auth), a published community Agent Skills hub (FalconClaw SkillsHub, 17 skills), and the Neubird Falcon desktop workspace. Backed by Mayfield.
finops:
- has_sources: true
  method: derived
  name: Neubird Finops
  primary_unit: ''
  service_category: ''
  slug: neubird-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neubird.png
layout: provider
mcp_servers:
- description: Official Model Context Protocol server for NeuBird AI (The Production Operations Agent). Lets AI assistants like Claude Code, Cursor, and GitHub Copilot drive NeuBird's autonomous incident investigati
  name: Neubird MCP Server
  slug: neubird
modified: '2026-10-06'
name: Neubird
nav: Providers
network: true
overview: 'Neubird is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI SRE, Incident Response, and Observability.


  Neubird''s developer surface includes documentation, API reference, quickstart, authentication, sandbox, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Neubird Plans Pricing
  plan_count: 2
  slug: neubird-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 37.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 76.7
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 38.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neubird/neubird-2026-08-07T184959.png
security:
- kind: authentication
  name: Neubird Authentication
  slug: neubird-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Neubird Domain Security
  slug: neubird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Neubird Trust Center
  slug: neubird-trust-center
  summary_line: SOC 2
slug: neubird
tags:
- Company
- Artificial Intelligence
- AI SRE
- Incident Response
- Observability
- DevOps
- AIOps
- Root Cause Analysis
- MCP
- AI Agents
- Incident Management
website: https://neubird.ai
---
