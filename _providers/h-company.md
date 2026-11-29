---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: quarter
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: H Company Agentic Access
  operation_count: 69
  slug: h-company-agentic-access
  summary_line: 69 operations · 43 acting
api_count: 1
apis:
- description: OpenAI-compatible inference API serving the Holo3 and Holo3.1 vision-language models for computer use — chat completions with structured outputs, reasoning, and image inputs, plus runtime model discov
  name: H Company Holo Models API
  slug: h-company-holo-models
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Agents API from H Company — 2 operation(s) for agents.
  name: H Company Agents API
  slug: h-company-agents-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Browser Profiles API from H Company — 6 operation(s) for browser profiles.
  name: H Company Browser Profiles API
  slug: h-company-browser-profiles-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: The Environments API from H Company — 2 operation(s) for environments.
  name: H Company Environments API
  slug: h-company-environments-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The quota API from H Company — 1 operation(s) for quota.
  name: H Company Quota API
  slug: h-company-quota-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Schedules API from H Company — 6 operation(s) for schedules.
  name: H Company Schedules API
  slug: h-company-schedules-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Sessions API from H Company — 15 operation(s) for sessions.
  name: H Company Sessions API
  slug: h-company-sessions-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: The Skills API from H Company — 2 operation(s) for skills.
  name: H Company Skills API
  slug: h-company-skills-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Vaults API from H Company — 4 operation(s) for vaults.
  name: H Company Vaults API
  slug: h-company-vaults-api
- baseURL: https://agp.eu.hcompany.ai/api/v2
  baseurl_source: declared
  description: The Webhooks API from H Company — 5 operation(s) for webhooks.
  name: H Company Webhooks API
  slug: h-company-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: H Company Webhooks
  slug: h-company-webhooks
collections:
- collection_type: open
  name: Computer-Use Agents API
  slug: open-h-company-agents-api
- collection_type: open
  name: Computer-Use Agents Browser Profiles API
  slug: open-h-company-browser-profiles-api
- collection_type: open
  name: Computer-Use Agents Environments API
  slug: open-h-company-environments-api
- collection_type: open
  name: Computer-Use Agents quota API
  slug: open-h-company-quota-api
- collection_type: open
  name: Computer-Use Agents Schedules API
  slug: open-h-company-schedules-api
- collection_type: open
  name: Computer-Use Agents Sessions API
  slug: open-h-company-sessions-api
- collection_type: open
  name: Computer-Use Agents Skills API
  slug: open-h-company-skills-api
- collection_type: open
  name: Computer-Use Agents Vaults API
  slug: open-h-company-vaults-api
- collection_type: open
  name: Computer-Use Agents Webhooks API
  slug: open-h-company-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/h-company/plans/h-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/h-company-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/h-company/capabilities/h-company-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/h-company-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/h-company/overlays/h-company-computer-use-agents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/h-company-computer-use-agents-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.hcompany.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.hcompany.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hub.hcompany.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://agp.hcompany.ai/share/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://hub.hcompany.ai/computer-use-agents/quickstart
- group: company
  title: ''
  type: Blog
  url: https://hcompany.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hcompai
- group: operate
  title: ''
  type: Support
  url: https://hcompany.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://hcompany.ai/holo-models-api
- group: start
  title: ''
  type: SignUp
  url: https://portal.hcompany.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hcompany.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hcompany.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/h-company/authentication/h-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/h-company-authentication.yml
- group: agent
  href: https://artifacts.apis.io/h-company/agentic-access/h-company-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/h-company-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/h-company/security/h-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/h-company-domain-security.yml
- group: build
  href: https://artifacts.apis.io/h-company/packages/h-company-packages.yml
  title: ''
  type: Packages
  url: packages/h-company-packages.yml
- group: build
  href: https://artifacts.apis.io/h-company/packages/h-company-packages.yml
  title: ''
  type: SDKs
  url: packages/h-company-packages.yml
- group: build
  href: https://artifacts.apis.io/h-company/cli/h-company-cli.yml
  title: ''
  type: CLI
  url: cli/h-company-cli.yml
- group: agent
  href: https://artifacts.apis.io/h-company/mcp/h-company-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/h-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/h-company/llms/h-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/h-company-llms.txt
- group: design
  href: https://artifacts.apis.io/h-company/conventions/h-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/h-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/h-company/conventions/h-company-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/h-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/h-company/errors/h-company-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/h-company-problem-types.yml
- group: design
  href: https://artifacts.apis.io/h-company/lifecycle/h-company-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/h-company-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://hub.hcompany.ai/models
- group: operate
  href: https://artifacts.apis.io/h-company/changelog/h-company-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/h-company-changelog.yml
- group: design
  href: https://artifacts.apis.io/h-company/conformance/h-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/h-company-conformance.yml
- group: design
  href: https://artifacts.apis.io/h-company/data-model/h-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/h-company-data-model.yml
- group: design
  href: https://artifacts.apis.io/h-company/asyncapi/h-company-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/h-company-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/h-company/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/h-company/terms/h-company-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/h-company-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/h-company/privacy/h-company-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/h-company-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/h-company/deprecation/h-company-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/h-company-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/h-company/eligibility/h-company-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/h-company-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/h-company/ai-preferences/h-company-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/h-company-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/h-company/data-license/h-company-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/h-company-data-license.yml
created: '2026-07-17'
description: 'H Company (hcompany.ai) is a Paris-based AI lab, backed by Accel and Creandum, that builds the Holo family of vision-language models and a Computer-Use Agents platform for automating work on browsers and desktops. It ships two public APIs: the Computer-Use Agents API (agp, /api/v2) for launching, steering, scheduling, and observing autonomous agent sessions — with reusable agents, skills, environments, browser profiles, vaults, and signed webhooks — and the OpenAI-compatible Holo Models API (/v1) serving the Holo3 and Holo3.1 models. Typed Python and TypeScript SDKs (hai-agents), a hai CLI, an official MCP server, and idempotent, region-isolated (EU/US) REST round out an agent-native developer surface.'
finops:
- has_sources: true
  method: derived
  name: H Company Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: h-company-finops
  template: false
image: https://framerusercontent.com/assets/Xk8HZOz0eejLsPdcyokpuQJa3c.png
layout: provider
mcp_servers:
- description: Remote MCP server at agp.eu.hcompany.ai over HTTP; 6 tools listed.
  name: H Company MCP Server
  slug: hai-agents
modified: '2026-07-19'
name: H Company
nav: Providers
network: true
overview: 'H Company publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agents API, Browser Profiles API, Environments API, and 7 more. Tagged areas include Artificial Intelligence, Agents, Computer Use, Automation, and Machine Learning.


  The H Company catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  H Company''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 32 more developer resources.'
plans:
- name: H Company Plans Pricing
  plan_count: 9
  slug: h-company-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: H Company API Rules
  rule_count: 55
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 14
  slug: h-company-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 17.9
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.31
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 68.9
    developer_ergonomics: 73.2
    discoverability: 75.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/h-company/h-company-2026-07-25T220500.png
security:
- kind: authentication
  name: H Company Authentication
  slug: h-company-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: H Company Domain Security
  slug: h-company-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 4
skills:
- name: Define reusable agents, skills, and environments
  slug: h-company-define-agents-and-environments
- name: hai-agents
  slug: h-company-hai-agents-published-SKILL
- name: Run a browser agent to completion
  slug: h-company-run-a-browser-agent
- name: Schedule sessions and receive webhook notifications
  slug: h-company-schedule-and-webhook-sessions
slug: h-company
tags:
- Artificial Intelligence
- Agents
- Computer Use
- Automation
- Machine Learning
- Browser Automation
- LLM
- MCP
- Developer Tools
- Foundation Models
website: https://www.hcompany.ai/
---
