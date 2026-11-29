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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.9
  scored_at: '2026-11-28'
api_count: 3
apis:
- description: Open-source Python framework for building agents with memory, knowledge, and tools. Provides Agent, Team, Workflow, Tools, Memory, Knowledge, and Storage primitives. Multi-modal and type-safe; support
  name: Agno Python Framework
  slug: agno-framework
- description: Pre-built FastAPI runtime that exposes 50+ REST, SSE, and WebSocket endpoints for running agents, teams, and workflows in production. Deployable as a Docker container in any cloud or data center, keep
  name: AgentOS Runtime API
  slug: agentos-runtime
- description: Hosted web UI at os.agno.com for managing, monitoring, debugging, and testing AgentOS deployments. Connects directly from the browser to the customer's AgentOS runtime without proxying data through Ag
  name: AgentOS Control Plane
  slug: agentos-control-plane
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/phidata/plans/phidata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phidata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/phidata/rate-limits/phidata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phidata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/phidata/finops/phidata-finops.yml
  title: ''
  type: FinOps
  url: finops/phidata-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/agno-agi/agno/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/agno-agi/agno/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/agno-agi/agno/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/agno-agi/agno/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/agno-agi/agno/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/phidata/security/phidata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phidata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agno.com
- group: company
  title: ''
  type: Website
  url: https://www.phidata.com
- group: start
  title: ''
  type: Portal
  url: https://docs.agno.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agno.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/agno-agi
- group: other
  title: ''
  type: Repository
  url: https://github.com/agno-agi/agno
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/agno/
- group: start
  title: ''
  type: Login
  url: https://os.agno.com
- group: build
  title: ''
  type: Examples
  url: https://docs.agno.com/examples/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.agno.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agno.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agno.com/privacy
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/4MtYHHrgA8
created: '2026-05-23'
description: Agno (formerly Phidata) is a Python framework, runtime, and control plane for building, running, and managing fleets of AI agents. The core agno library provides Agent, Team, Workflow, Tools, Memory, and Knowledge primitives across many LLM providers. AgentOS adds a FastAPI runtime with 50+ REST/SSE/WebSocket endpoints, plus a hosted control plane UI at os.agno.com for tracing, scheduling, RBAC, audit, and human approval - while user data stays inside the customer's own cloud.
finops:
- has_sources: false
  method: generated
  name: Phidata / Agno Finops
  primary_unit: ''
  service_category: API
  slug: phidata-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phidata.png
layout: provider
modified: '2026-05-23'
name: Phidata / Agno
nav: Providers
network: true
overview: 'Phidata / Agno is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Agno, Phidata, Python, and Framework.


  Phidata / Agno''s developer surface includes developer portal, documentation, GitHub presence, code examples, engineering blog, and 17 more developer resources.'
plans:
- name: Phidata / Agno Plans Pricing
  plan_count: 1
  slug: phidata-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Phidata / Agno Rate Limits
  slug: phidata-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 4.25
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 33.3
    discoverability: 78.6
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 24.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phidata/phidata-2026-06-20T191648.png
security:
- kind: domain-security
  name: Phidata / Agno Domain Security
  slug: phidata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phidata
tags:
- AI Agents
- Agno
- Phidata
- Python
- Framework
- Runtime
- AgentOS
- Multi-Agent
- Memory
- Tools
- Open Source
website: https://agno.com
---
