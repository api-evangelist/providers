---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'Cosmos is Augment''s unified agents platform for agentic software development at organizational scale. It bundles specialized agents — Work Dispatcher (triage), PR Author (first commit through merge), '
  name: Augment Cosmos
  slug: cosmos
- description: Auggie is Augment's command-line interface that brings the Augment agent, Context Engine, and tool integrations to the terminal for local development.
  name: Auggie CLI
  slug: auggie-cli
- description: IDE plugin that surfaces Augment's Context Engine and agent capabilities inside Visual Studio Code for completion, chat, and inline edits.
  name: Augment for Visual Studio Code
  slug: vscode-plugin
- description: IDE plugin for IntelliJ IDEA, PyCharm, GoLand, and other JetBrains IDEs.
  name: Augment for JetBrains
  slug: jetbrains-plugin
- description: Proprietary indexing and retrieval engine that gives Augment's agents codebase-aware context — intelligent file selection, organization knowledge, and shared memory across agents — and underpins every
  name: Augment Context Engine
  slug: context-engine
artifact_total: 27
common:
- group: commercial
  href: https://artifacts.apis.io/augment-code/plans/augment-code-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/augment-code-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/augment-code/rate-limits/augment-code-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/augment-code-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/augment-code/finops/augment-code-finops.yml
  title: ''
  type: FinOps
  url: finops/augment-code-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.augmentcode.com/
- group: auth
  href: https://artifacts.apis.io/augment-code/security/augment-code-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/augment-code-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/augment-code/security/augment-code-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/augment-code-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.augmentcode.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.augmentcode.com
- group: company
  title: ''
  type: Blog
  url: https://www.augmentcode.com/blog
- group: start
  title: ''
  type: Signup
  url: https://www.augmentcode.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.augmentcode.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://docs.augmentcode.com
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.augmentcode.com/llms.txt
- group: other
  href: https://artifacts.apis.io/augment-code/compliance/augment-code-compliance.yml
  title: ''
  type: Attestations
  url: compliance/augment-code-compliance.yml
created: '2026-05-23'
description: Augment Code is a context-aware AI platform for software engineering teams. The flagship is Cosmos, a "unified agents platform" for agentic software development at organizational scale, packaged as a set of specialized agents — Work Dispatcher (triages tickets), PR Author (drives tasks from first commit through merge), Pair Review and Deep Code Review (inline review feedback), and Tester (verification of changes end-to-end). The product also ships the Auggie CLI for local use and IDE plugins for Visual Studio Code and JetBrains. Augment is built around a proprietary Context Engine for codebase understanding and a unified agents runtime with scheduling, sandboxed execution, and human-in-the-loop escalation. Deployment options span local, managed cloud, customer cloud (AWS, GCP), and on-premises. As of this writing Augment does not advertise a public REST API — it is a product-led, partner-driven surface — so this profile documents the product surfaces and developer resources
  rather than endpoint shapes.
features:
- description: Codebase-aware indexing and retrieval that powers every agent and IDE integration.
  name: Context Engine
- description: Cosmos runs Work Dispatcher, PR Author, Pair Review, Deep Code Review, and Tester agents under one scheduling and sandboxing layer.
  name: Unified Agents Platform
- description: Agents escalate to humans when confidence drops or policy requires review.
  name: Human-in-the-Loop
- description: Shared knowledge and memory across agents and engineers in the same org.
  name: Organizational Memory
- description: Bring Augment's agent and Context Engine to a local terminal.
  name: Auggie CLI
- description: First-party VS Code and JetBrains plugins.
  name: IDE Plugins
- description: Run on local laptops and dev VMs, in managed Augment cloud, in customer-owned AWS or GCP, or fully on-premises.
  name: Flexible Deployment
finops:
- has_sources: false
  method: generated
  name: Augment Code Finops
  primary_unit: ''
  service_category: API
  slug: augment-code-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/augment-code.png
integrations:
- description: PR Author opens and updates pull requests; Pair Review and Deep Code Review post inline review feedback.
  name: GitHub
- description: Agent notifications and human-in-the-loop interactions in Slack channels.
  name: Slack
- description: Work Dispatcher reads tickets and routes work to specialized agents.
  name: Jira
- description: Cosmos integrates with CI for build, test, and verification signal.
  name: CI Systems
- description: Customer-cloud deployment supported on AWS and GCP, plus on-premises.
  name: AWS and GCP
layout: provider
mcp_servers:
- description: Remote MCP server at docs.augmentcode.com over HTTP; 3 tools listed.
  name: Augment Code MCP Server
  slug: augment-code
modified: '2026-05-23'
name: Augment Code
nav: Providers
network: true
overview: 'Augment Code is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Coding Agents, Context Engine, IDE Plugin, Cosmos, and Auggie CLI.


  Augment Code''s developer surface includes developer portal, documentation, engineering blog, signup flow, pricing, support, and 8 more developer resources.'
plans:
- name: Augment Code Plans Pricing
  plan_count: 1
  slug: augment-code-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Augment Code Rate Limits
  slug: augment-code-rate-limits
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 19.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 18.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/augment-code/augment-code-2026-06-20T172557.png
security:
- kind: domain-security
  name: Augment Code Domain Security
  slug: augment-code-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Augment Code Trust Center
  slug: augment-code-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: augment-code
tags:
- AI Coding Agents
- Context Engine
- IDE Plugin
- Cosmos
- Auggie CLI
- Software Engineering
use_cases:
- description: Work Dispatcher triages tickets and dispatches work to PR Author, which drives commits through merge.
  name: Ticket-to-PR Automation
- description: Pair Review and Deep Code Review give inline PR feedback at organization scale.
  name: Automated Code Review
- description: The Tester agent exercises changes end-to-end before they ship.
  name: Test Generation and Verification
- description: IDE plugins and Auggie CLI let individual engineers code with the Context Engine in the loop.
  name: Codebase-Aware Development
website: https://www.augmentcode.com/
---
