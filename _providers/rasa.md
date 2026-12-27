---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Rasa Agentic Access
  operation_count: 20
  slug: rasa-agentic-access
  summary_line: 20 operations · 14 acting
api_count: 2
apis:
- baseURL: http://localhost:5005
  baseurl_source: declared
  description: The Domain API from Rasa — 1 operation(s) for domain.
  name: Rasa Domain API
  slug: rasa-domain-api
- baseURL: http://localhost:5005
  baseurl_source: declared
  description: The Model API from Rasa — 6 operation(s) for model.
  name: Rasa Model API
  slug: rasa-model-api
- baseURL: http://localhost:5005
  baseurl_source: declared
  description: The Rasa SDK Action Server Endpoint API from Rasa — 1 operation(s) for rasa sdk action server endpoint.
  name: Rasa SDK Action Server Endpoint API
  slug: rasa-rasa-sdk-action-server-endpoint-api
- baseURL: http://localhost:5005
  baseurl_source: declared
  description: The Server Information API from Rasa — 3 operation(s) for server information.
  name: Rasa Server Information API
  slug: rasa-server-information-api
- baseURL: http://localhost:5005
  baseurl_source: declared
  description: The Tracker API from Rasa — 7 operation(s) for tracker.
  name: Rasa Tracker API
  slug: rasa-tracker-api
artifact_total: 18
collections:
- collection_type: open
  name: Rasa SDK - Action Server Endpoint Domain API
  slug: open-rasa-domain-api
- collection_type: open
  name: Rasa SDK - Action Server Endpoint Domain Model API
  slug: open-rasa-model-api
- collection_type: open
  name: Rasa SDK - Action Server Endpoint Domain Rasa SDK Action Server Endpoint API
  slug: open-rasa-rasa-sdk-action-server-endpoint-api
- collection_type: open
  name: Rasa SDK - Action Server Endpoint Domain Server Information API
  slug: open-rasa-server-information-api
- collection_type: open
  name: Rasa SDK - Action Server Endpoint Domain Tracker API
  slug: open-rasa-tracker-api
common:
- group: commercial
  href: https://artifacts.apis.io/rasa/plans/rasa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rasa-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://rasa.com/blog
- group: other
  href: https://artifacts.apis.io/rasa/capabilities/rasa-capability-edges.yml
  title: Rasa Business Capability Map
  type: CapabilityMap
  url: capabilities/rasa-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/rasa/overlays/rasa-action-server-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rasa-action-server-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/rasa/security/rasa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rasa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rasa/agentic-access/rasa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rasa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rasa/authentication/rasa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rasa-authentication.yml
- group: design
  href: https://artifacts.apis.io/rasa/conventions/rasa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rasa-conventions.yml
- group: design
  href: https://artifacts.apis.io/rasa/conformance/rasa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rasa-conformance.yml
- group: build
  href: https://artifacts.apis.io/rasa/packages/rasa-packages.yml
  title: ''
  type: Packages
  url: packages/rasa-packages.yml
- group: build
  href: https://artifacts.apis.io/rasa/packages/rasa-packages.yml
  title: ''
  type: SDKs
  url: packages/rasa-packages.yml
- group: build
  href: https://artifacts.apis.io/rasa/cli/rasa-cli.yml
  title: ''
  type: CLI
  url: cli/rasa-cli.yml
- group: agent
  href: https://artifacts.apis.io/rasa/mcp/rasa-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rasa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rasa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/rasa/llms/rasa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rasa-llms.txt
- group: agent
  href: https://artifacts.apis.io/rasa/well-known/rasa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rasa-well-known.yml
- group: start
  href: https://artifacts.apis.io/rasa/sandbox/rasa-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rasa-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rasa/lifecycle/rasa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rasa-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://rasa.com/docs/reference/changelogs/compatibility-matrix/
- group: operate
  href: https://artifacts.apis.io/rasa/changelog/rasa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rasa-changelog.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rasa.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://rasa.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://rasa.com/docs/reference/overview/
- group: start
  title: ''
  type: Quickstart
  url: https://rasa.com/docs/learn/quickstart/pro/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RasaHQ
- group: company
  title: ''
  type: Blog
  url: https://blog.rasa.com/
- group: operate
  title: ''
  type: Support
  url: https://forum.rasa.com
- group: commercial
  title: ''
  type: Pricing
  url: https://rasa.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://rasa.com/rasa-pro-developer-edition-license-key-request
- group: company
  title: ''
  type: Website
  url: https://rasa.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rasahq/rasa-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rasahq/rasa-community-resources
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rasahq/rasa-cursor-plugin
created: '2026-07-17'
description: Rasa is an open-core conversational AI framework for enterprises, built by Rasa Technologies GmbH, that natively leverages generative AI through CALM (Conversational AI with Language Models) to build reliable text and voice assistants. Rasa Pro is the pro-code framework (with Flows, custom actions, channel connectors, multi-LLM routing, observability and Kubernetes deployment); Rasa Studio is the companion no-code UI; and Rasa Open Source provides the underlying NLU and dialogue-management framework. The self-hosted runtime exposes an HTTP API for managing conversation trackers and training, testing and loading models, plus a Python SDK action server for custom actions.
finops:
- has_sources: true
  method: derived
  name: Rasa Finops
  primary_unit: ''
  service_category: ''
  slug: rasa-finops
  template: true
image: https://rasa.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Rasa
nav: Providers
network: true
overview: 'Rasa publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Domain API, Model API, SDK Action Server Endpoint API, and 2 more. Tagged areas include Company, Artificial Intelligence, Conversational AI, Chatbots, and Voice Assistant.


  The Rasa catalog on APIs.io includes 1 Spectral governance ruleset.


  Rasa''s developer surface includes engineering blog, authentication, CLI, sandbox, changelog, documentation, API reference, and 26 more developer resources.'
plans:
- name: Rasa Plans Pricing
  plan_count: 2
  slug: rasa-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Rasa API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 7
  slug: rasa-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 17.9
      score: 13.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.93
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 86.0
    discoverability: 64.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rasa/rasa-2026-08-17T081447.png
security:
- kind: authentication
  name: Rasa Authentication
  slug: rasa-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Rasa Domain Security
  slug: rasa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Send a message to a conversation and read the tracker
  slug: rasa-converse-with-assistant
  url: https://artifacts.apis.io/rasa/skills/rasa-converse-with-assistant.md
- name: Train a Rasa model and load it on the server
  slug: rasa-train-and-load-model
  url: https://artifacts.apis.io/rasa/skills/rasa-train-and-load-model.md
slug: rasa
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Chatbots
- Voice Assistant
- Natural Language Understanding
- LLM
- Machine Learning
- Agents
website: https://rasa.com
---
