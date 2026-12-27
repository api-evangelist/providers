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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Positron Agentic Access
  operation_count: 23
  slug: positron-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 2
apis:
- baseURL: https://api.positron.ai/
  baseurl_source: declared
  description: The access_tokens API from Positron — 3 operation(s) for access_tokens.
  name: Positron Access Tokens API
  slug: positron-access-tokens-api
- baseURL: https://api.positron.ai/
  baseurl_source: declared
  description: The completion API from Positron — 2 operation(s) for completion.
  name: Positron Completion API
  slug: positron-completion-api
- baseURL: https://api.positron.ai/
  baseurl_source: declared
  description: The models API from Positron — 5 operation(s) for models.
  name: Positron Models API
  slug: positron-models-api
- baseURL: https://api.positron.ai/
  baseurl_source: declared
  description: The service_nodes API from Positron — 2 operation(s) for service_nodes.
  name: Positron Service Nodes API
  slug: positron-service-nodes-api
- baseURL: https://api.positron.ai/
  baseurl_source: declared
  description: The users API from Positron — 3 operation(s) for users.
  name: Positron Users API
  slug: positron-users-api
artifact_total: 19
collections:
- collection_type: open
  name: Olivaw Admin Access Tokens API
  slug: open-positron-access-tokens-api
- collection_type: open
  name: Olivaw Admin API
  slug: open-positron-admin
- collection_type: open
  name: Olivaw OpenAI Completion API
  slug: open-positron-completion-api
- collection_type: open
  name: Olivaw OpenAI API
  slug: open-positron-inference
- collection_type: open
  name: Positron Models API
  slug: open-positron-models-api
- collection_type: open
  name: Olivaw Admin Service Nodes API
  slug: open-positron-service-nodes-api
- collection_type: open
  name: Olivaw Admin Users API
  slug: open-positron-users-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/positron-ai/admin-api-docs/issues
- group: agent
  href: https://artifacts.apis.io/positron/mcp/positron-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/positron-mcp.yml
- group: auth
  href: https://artifacts.apis.io/positron/security/positron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/positron-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/positron/agentic-access/positron-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/positron-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.positron.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.positron.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://support.positron.ai/api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://support.positron.ai/api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://support.positron.ai/user-guide
- group: operate
  title: ''
  type: Support
  url: https://www.positron.ai/contact-sales
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/positron-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.positron.ai/release-notes
- group: operate
  href: https://artifacts.apis.io/positron/changelog/positron-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/positron-changelog.yml
- group: company
  title: ''
  type: Press
  url: https://www.positron.ai/press
- group: company
  title: ''
  type: Careers
  url: https://www.positron.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/positron-ai/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/positron_ai
- group: docs
  href: https://artifacts.apis.io/positron/openapi/_original/positron-inference-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/positron-inference-openapi.yml
- group: docs
  href: https://artifacts.apis.io/positron/openapi/_original/positron-admin-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/positron-admin-openapi.yml
- group: auth
  href: https://artifacts.apis.io/positron/authentication/positron-authentication.yml
  title: ''
  type: Authentication
  url: authentication/positron-authentication.yml
- group: design
  href: https://artifacts.apis.io/positron/conventions/positron-conventions.yml
  title: ''
  type: Conventions
  url: conventions/positron-conventions.yml
- group: design
  href: https://artifacts.apis.io/positron/errors/positron-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/positron-problem-types.yml
- group: design
  href: https://artifacts.apis.io/positron/data-model/positron-data-model.yml
  title: ''
  type: DataModel
  url: data-model/positron-data-model.yml
- group: design
  href: https://artifacts.apis.io/positron/lifecycle/positron-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/positron-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/positron/conformance/positron-conformance.yml
  title: ''
  type: Conformance
  url: conformance/positron-conformance.yml
- group: build
  href: https://artifacts.apis.io/positron/packages/positron-packages.yml
  title: ''
  type: Packages
  url: packages/positron-packages.yml
- group: agent
  href: https://artifacts.apis.io/positron/well-known/positron-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/positron-well-known.yml
- group: agent
  href: https://artifacts.apis.io/positron/llms/positron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/positron-llms.txt
- group: other
  href: https://artifacts.apis.io/positron/overlays/positron-inference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/positron-inference-overlay.yaml
- group: other
  href: https://artifacts.apis.io/positron/overlays/positron-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/positron-admin-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/positron/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-08-02'
description: 'Positron AI is a US-based generative-AI hardware company founded in 2023 and headquartered in Reno, Nevada, building purpose-built Transformer inference accelerators as an alternative to GPU-based inference infrastructure. Its shipping product, Atlas, is a rack inference appliance built on eight in-house Archer accelerators (256 GB HBM) and dual AMD EPYC Genoa processors, with the next-generation Asimov silicon and Titan system slated for 2027. Positron exposes its inference fleet through "Olivaw", a serving and administration layer that publishes two documented HTTP APIs: an OpenAI-compatible completions API (models, chat completions, text completions, with server-sent-event streaming) so existing OpenAI client code can be repointed at a Positron endpoint, and an administrative API for managing models, service nodes, users, and access tokens on an appliance or hosted cluster. The company raised a $230M Series B in February 2026 at a valuation above $1B from ARENA, Jump Trading,
  Unless, the Qatar Investment Authority, Arm, Helena, DFJ Growth, Atreides, Valor, Resilience Reserve, Flume Ventures and 1517 Fund.'
image: https://www.positron.ai/opengraph-image-pwu6ef.png
layout: provider
modified: '2026-08-02'
name: Positron
nav: Providers
network: true
overview: 'Positron publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Access Tokens API, Completion API, Models API, and 2 more. Tagged areas include Artificial Intelligence, Inference, Inference Hardware, AI Accelerators, and LLM.


  The Positron catalog on APIs.io includes 1 Spectral governance ruleset.


  Positron''s developer surface includes documentation, API reference, getting-started guide, support, changelog, authentication, and 25 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Positron API Rules
  rule_count: 54
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 6
  slug: positron-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.5
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 50.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/positron/positron-2026-09-02T151823.png
security:
- kind: authentication
  name: Positron Authentication
  slug: positron-authentication
  summary_line: apiKey/http-bearer · 2 schemes
- kind: domain-security
  name: Positron Domain Security
  slug: positron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Issue and revoke Positron access tokens
  slug: positron-issue-and-revoke-access-tokens
  url: https://artifacts.apis.io/positron/skills/positron-issue-and-revoke-access-tokens.md
- name: Manage Positron models and service nodes
  slug: positron-manage-models-and-nodes
  url: https://artifacts.apis.io/positron/skills/positron-manage-models-and-nodes.md
- name: Run a chat completion on Positron
  slug: positron-run-chat-completion
  url: https://artifacts.apis.io/positron/skills/positron-run-chat-completion.md
slug: positron
tags:
- Artificial Intelligence
- Inference
- Inference Hardware
- AI Accelerators
- LLM
- Transformers
- OpenAI-Compatible
- Machine Learning
- Semiconductors
- Data Center
- Llm Serving
- Model Hosting
website: https://www.positron.ai/
---
