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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.pathmind.com
  baseurl_source: declared
  description: The Model Upload API from Pathmind — 1 operation(s) for model upload.
  name: Pathmind Model Upload API
  slug: skymind-model-upload-api
- baseURL: https://api.pathmind.com
  baseurl_source: declared
  description: The Projects API from Pathmind — 1 operation(s) for projects.
  name: Pathmind Projects API
  slug: skymind-projects-api
artifact_total: 8
collections:
- collection_type: open
  name: Pathmind Model Upload API
  slug: open-skymind-model-upload-api
- collection_type: open
  name: Pathmind Projects API
  slug: open-skymind-projects-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PathmindAI/pathmind-webapp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PathmindAI/pathmind-webapp/releases
- group: agent
  href: https://artifacts.apis.io/skymind/skills/skymind-upload-anylogic-model.md
  title: ''
  type: AgentSkill
  url: skills/skymind-upload-anylogic-model.md
- group: other
  href: https://artifacts.apis.io/skymind/overlays/skymind-pathmind-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skymind-pathmind-overlay.yaml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/PathmindAI/pathmind-webapp/blob/dev/LICENSE
- group: company
  title: ''
  type: Website
  url: https://pathmind.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PathmindAI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/PathmindAI/pathmind-webapp
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/PathmindAI/pathmind-api/blob/main/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/PathmindAI/pathmind-webapp/blob/dev/pathmind-api/src/main/resources/openapi.yaml
- group: build
  href: https://artifacts.apis.io/skymind/packages/skymind-packages.yml
  title: ''
  type: Packages
  url: packages/skymind-packages.yml
- group: build
  href: https://artifacts.apis.io/skymind/packages/skymind-packages.yml
  title: ''
  type: SDKs
  url: packages/skymind-packages.yml
- group: agent
  href: https://artifacts.apis.io/skymind/well-known/skymind-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skymind-well-known.yml
- group: agent
  href: https://artifacts.apis.io/skymind/llms/skymind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skymind-llms.txt
- group: design
  href: https://artifacts.apis.io/skymind/conformance/skymind-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skymind-conformance.yml
- group: design
  href: https://artifacts.apis.io/skymind/lifecycle/skymind-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skymind-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/skymind/changelog/skymind-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skymind-changelog.yml
- group: auth
  href: https://artifacts.apis.io/skymind/security/skymind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skymind-domain-security.yml
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/skymind_stock/
created: '2026-08-05'
description: 'Pathmind (formerly Skymind, the company behind the Deeplearning4j open-source deep learning library) was a San Francisco reinforcement-learning company that let simulation engineers train RL policies against AnyLogic and Python simulations without writing machine-learning code. The product had three parts: the Pathmind Helper, an AnyLogic palette item that exposed a simulation''s observations, actions and reward function to Pathmind; a cloud training service where uploaded models became experiments; and Pathmind Serving, a FastAPI/Ray policy server that turned a trained policy into a REST prediction endpoint. A small first-party REST API (project listing and AnyLogic model upload, authenticated with an X-PM-API-TOKEN header) and a first-party Python simulation API on PyPI were published. Pathmind ceased operating in November 2021 — its own final release, pathmind-webapp v1.8.6, is titled "Final release - disabling sign-ups and upgrades" — and the app, API and marketing hosts
  no longer serve. The artifacts in this repository are the surviving public first-party surface, harvested from the company''s own GitHub organization and PyPI.'
image: https://raw.githubusercontent.com/PathmindAI/pathmind-webapp/dev/pathmind-webapp/src/main/resources/static/frontend/images/pathmind-logo-100x100.png
layout: provider
modified: '2026-09-15'
name: Pathmind
nav: Providers
network: true
overview: 'Pathmind publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Model Upload API and Projects API. Tagged areas include Company, Artificial Intelligence, Machine Learning, Reinforcement Learning, and Simulation.


  The Pathmind catalog on APIs.io includes 1 Spectral governance ruleset.


  Pathmind''s developer surface includes documentation, API reference, changelog, and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Pathmind API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: skymind-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
screenshot: https://apis.io/screenshots/skymind/skymind-2026-09-02T155819.png
security:
- kind: authentication
  name: Pathmind Authentication
  slug: skymind-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pathmind Domain Security
  slug: skymind-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: Upload an AnyLogic model to Pathmind
  slug: skymind-upload-anylogic-model
  url: https://artifacts.apis.io/skymind/skills/skymind-upload-anylogic-model.md
slug: skymind
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Reinforcement Learning
- Simulation
- Optimization
- Supply Chain
- Manufacturing
- Defunct
website: https://pathmind.com/
---
