---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
    auth_clarity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Open-source agent framework. There is no Google-hosted ADK API: `adk api_server` serves a self-hosted REST API (/list-apps, /run, /run_sse, /apps/{app}/users/{user}/sessions/{session}) on the develope'
  name: Google ADK
  slug: google-adk
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/google-adk/integrations/google-adk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-adk-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-adk/cli/google-adk-cli.yml
  title: ''
  type: CLI
  url: cli/google-adk-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-adk/changelog/google-adk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-adk-changelog.yml
- group: agent
  href: https://artifacts.apis.io/google-adk/llms/google-adk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-adk-llms.txt
- group: other
  href: https://artifacts.apis.io/google-adk/hosts/google-adk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-adk-hosts.yml
- group: other
  href: https://artifacts.apis.io/google-adk/vendors/google-adk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/google-adk-vendors.yml
- group: build
  href: https://artifacts.apis.io/google-adk/packages/google-adk-packages.yml
  title: ''
  type: SDKs
  url: packages/google-adk-packages.yml
- group: build
  href: https://artifacts.apis.io/google-adk/packages/google-adk-packages.yml
  title: ''
  type: Packages
  url: packages/google-adk-packages.yml
- group: auth
  href: https://artifacts.apis.io/google-adk/security/google-adk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-adk-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/google-adk/finops/google-adk-finops.yml
  title: ''
  type: FinOps
  url: finops/google-adk-finops.yml
- group: company
  title: ''
  type: Website
  url: https://adk.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/google/adk-python
- group: operate
  title: ''
  type: ChangeLog
  url: https://adk.dev/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://adk.dev/get-started/
- group: docs
  title: ''
  type: APIReference
  url: https://adk.dev/api-reference/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/adk-recipes
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/adk-go
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/adk-java
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/adk-js
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/adk-docs
created: '2026-03-27'
description: Agent Development Kit (ADK) is Google's open-source (Apache 2.0), code-first toolkit for building, evaluating and deploying AI agents and multi-agent systems, optimised for Gemini and Vertex AI but model-agnostic. It ships first-party SDKs for Python, TypeScript, Go, Java and Kotlin, an `adk` CLI with a local dev UI and a FastAPI api_server, A2A support, MCP tool integrations, evaluation tooling and deployment to Cloud Run, GKE and Vertex AI Agent Engine. Docs moved from google.github.io/adk-docs to adk.dev.
finops:
- has_sources: false
  method: generated
  name: Google Agent Development Kit (ADK) Finops
  primary_unit: request
  service_category: API
  slug: google-adk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-adk.png
layout: provider
modified: '2026-11-11'
name: Google Agent Development Kit (ADK)
nav: Providers
network: true
overview: 'Google Agent Development Kit (ADK) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, AI Automation, Agent Frameworks, Open Source, and SDK.


  Google Agent Development Kit (ADK)''s developer surface includes CLI, changelog, getting-started guide, API reference, and 17 more developer resources.'
plans:
- name: Google Agent Development Kit (ADK) Plans Pricing
  plan_count: 0
  slug: google-adk-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Google Agent Development Kit (ADK) Rate Limits
  slug: google-adk-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 19.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/google-adk/google-adk-2026-06-20T182003.png
security:
- kind: domain-security
  name: Google Agent Development Kit (ADK) Domain Security
  slug: google-adk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: google-adk
tags:
- AI Agents
- AI Automation
- Agent Frameworks
- Open Source
- SDK
- Multi-Agent Systems
- Gemini
website: https://adk.dev/
---
