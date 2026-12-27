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
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 27.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.kata.ai
  baseurl_source: declared
  description: Login and token issuance.
  name: Kata.ai Auth API
  slug: kataai-auth-api
- baseURL: https://api.kata.ai
  baseurl_source: declared
  description: Bot revisions and drafts.
  name: Kata.ai Bots API
  slug: kataai-bots-api
- baseURL: https://api.kata.ai
  baseurl_source: declared
  description: Messaging channels (LINE, Telegram, WhatsApp, etc.).
  name: Kata.ai Channels API
  slug: kataai-channels-api
- baseURL: https://api.kata.ai
  baseurl_source: declared
  description: Deployment versions of a project bot.
  name: Kata.ai Deployments API
  slug: kataai-deployments-api
- baseURL: https://api.kata.ai
  baseurl_source: declared
  description: Named environments binding a deployment version.
  name: Kata.ai Environments API
  slug: kataai-environments-api
- baseURL: https://api.kata.ai
  baseurl_source: declared
  description: Natural Language Understanding models.
  name: Kata.ai NLU API
  slug: kataai-nlu-api
- baseURL: https://geist.kata.ai
  baseurl_source: contract
  description: Run entity prediction against a deployed NLU model.
  name: Kata.ai Prediction API
  slug: kataai-prediction-api
- baseURL: https://api.kata.ai
  baseurl_source: declared
  description: A project bundles one Bot, CMS, and/or NLU.
  name: Kata.ai Projects API
  slug: kataai-projects-api
- baseURL: https://api.kata.ai
  baseurl_source: declared
  description: Teams and membership.
  name: Kata.ai Teams API
  slug: kataai-teams-api
arazzos:
- description: Log in, create a project, push a bot revision, cut a deployment version, and bind an environment.
  name: Build and deploy a Kata.ai bot
  slug: kataai-build-and-deploy-bot
artifact_total: 25
collections:
- collection_type: open
  name: Kata.ai NL Prediction Auth API
  slug: open-kataai-auth-api
- collection_type: open
  name: Kata.ai NL Prediction Auth Bots API
  slug: open-kataai-bots-api
- collection_type: open
  name: Kata.ai NL Prediction Auth Channels API
  slug: open-kataai-channels-api
- collection_type: open
  name: Kata.ai NL Prediction Auth Deployments API
  slug: open-kataai-deployments-api
- collection_type: open
  name: Kata.ai NL Prediction Auth Environments API
  slug: open-kataai-environments-api
- collection_type: open
  name: Kata.ai NL Prediction Auth NLU API
  slug: open-kataai-nlu-api
- collection_type: open
  name: Kata.ai NL Auth Prediction API
  slug: open-kataai-prediction-api
- collection_type: open
  name: Kata.ai NL Prediction Auth Projects API
  slug: open-kataai-projects-api
- collection_type: open
  name: Kata.ai NL Prediction Auth Teams API
  slug: open-kataai-teams-api
common:
- group: other
  href: https://artifacts.apis.io/kataai/capabilities/kataai-capability-edges.yml
  title: Kata.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/kataai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://kata.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kata.ai
- group: docs
  title: Kata Platform Documentation
  type: Documentation
  url: https://docs.kata.ai/kata-platform
- group: docs
  title: Kata.ai Public API Reference
  type: APIReference
  url: https://github.com/kata-ai/kata-platform-docs/blob/master/docs/api/kataai-public-api.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kata-ai
- group: start
  title: ''
  type: SignUp
  url: https://cx.kata.ai/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kata.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://kata.ai/contact
- group: docs
  href: https://artifacts.apis.io/kataai/openapi/_original/kataai-platform-openapi.yml
  title: Kata.ai Platform Public API (OpenAPI)
  type: OpenAPI
  url: openapi/_original/kataai-platform-openapi.yml
- group: docs
  href: https://artifacts.apis.io/kataai/openapi/_original/kataai-nlu-prediction-openapi.yml
  title: Kata.ai NL Prediction API (OpenAPI)
  type: OpenAPI
  url: openapi/_original/kataai-nlu-prediction-openapi.yml
- group: auth
  href: https://artifacts.apis.io/kataai/authentication/kataai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kataai-authentication.yml
- group: design
  href: https://artifacts.apis.io/kataai/conventions/kataai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kataai-conventions.yml
- group: design
  href: https://artifacts.apis.io/kataai/errors/kataai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kataai-problem-types.yml
- group: build
  href: https://artifacts.apis.io/kataai/packages/kataai-packages.yml
  title: ''
  type: Packages
  url: packages/kataai-packages.yml
- group: build
  href: https://artifacts.apis.io/kataai/cli/kataai-cli.yml
  title: ''
  type: CLI
  url: cli/kataai-cli.yml
- group: design
  href: https://artifacts.apis.io/kataai/components/kataai-components.yml
  title: ''
  type: Components
  url: components/kataai-components.yml
- group: design
  href: https://artifacts.apis.io/kataai/data-model/kataai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kataai-data-model.yml
- group: design
  href: https://artifacts.apis.io/kataai/conformance/kataai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kataai-conformance.yml
- group: design
  href: https://artifacts.apis.io/kataai/lifecycle/kataai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kataai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kataai/security/kataai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kataai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kataai/mcp/kataai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kataai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kataai/llms/kataai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kataai-llms.txt
- group: other
  href: https://artifacts.apis.io/kataai/overlays/kataai-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kataai-platform-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kataai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kataai/arazzo/_index.yml
  title: Kata.ai Arazzo workflow catalog
  type: Arazzo
  url: arazzo/_index.yml
created: '2026-07-17'
description: Kata.ai is an Indonesian enterprise conversational-AI company that builds AI agents and chatbots for customer experience, marketing, sales, and HR across financial services, retail, healthcare, automotive, and government. Its developer-facing Kata Platform lets teams create bot projects that bundle a Bot, CMS, and a Natural Language Understanding (NLU) model, then deploy them and connect messaging channels such as LINE, Telegram, WhatsApp, Facebook Messenger, Slack, and Qiscus. Kata.ai exposes a public REST API for managing projects, bots, deployments, environments, channels, teams, and NLUs, an NL Prediction API for entity extraction from a trained model, the kata command line tool, and the Aksara design system. Backed by 500 Global.
image: https://kata.ai/favicon.ico
layout: provider
modified: '2026-07-19'
name: Kata.ai
nav: Providers
network: true
overview: 'Kata.ai publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Bots API, Channels API, and 6 more. Tagged areas include Company, Conversational AI, Chatbots, AI Agents, and Natural Language Understanding.


  The Kata.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  Kata.ai''s developer surface includes documentation, API reference, signup flow, support, authentication, CLI, and 20 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Kata.ai API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: kataai-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 17.9
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 22.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.82
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/kataai/kataai-2026-07-25T223526.png
security:
- kind: authentication
  name: Kata.ai Authentication
  slug: kataai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Kata.ai Domain Security
  slug: kataai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Build and deploy a Kata.ai bot
  slug: kataai-build-and-deploy-bot
  url: https://artifacts.apis.io/kataai/skills/kataai-build-and-deploy-bot.md
- name: Connect a messaging channel
  slug: kataai-connect-channel
  url: https://artifacts.apis.io/kataai/skills/kataai-connect-channel.md
- name: Predict entities with an NLU model
  slug: kataai-predict-nlu
  url: https://artifacts.apis.io/kataai/skills/kataai-predict-nlu.md
slug: kataai
tags:
- Company
- Conversational AI
- Chatbots
- AI Agents
- Natural Language Understanding
- Customer Experience
- Messaging
- Indonesia
- Bots
website: https://kata.ai
---
