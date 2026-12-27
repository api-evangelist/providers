---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Jupyter Agentic Access
  operation_count: 30
  slug: jupyter-agentic-access
  summary_line: 30 operations · 17 acting · 1 human-in-the-loop
api_count: 12
apis:
- description: Backend that powers Jupyter Notebook, JupyterLab, and other Jupyter web applications. Exposes the core REST API and the WebSocket messaging endpoints used to communicate with kernels.
  name: Jupyter Server
  slug: jupyter-server
- description: Multi-user server for Jupyter notebooks. Manages authentication, spawns and proxies multiple instances of the single-user Jupyter notebook server, and exposes a REST API for users, groups, services, t
  name: JupyterHub
  slug: jupyterhub
- description: Next-generation web-based interactive development environment for notebooks, code, and data, with a JupyterLab Server REST API for settings, workspaces, themes, translations, and licenses.
  name: JupyterLab
  slug: jupyterlab
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Config API from Jupyter — 1 operation(s) for config.
  name: Jupyter Config API
  slug: jupyter-config-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Contents API from Jupyter — 3 operation(s) for contents.
  name: Jupyter Contents API
  slug: jupyter-contents-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Jupyter Server REST API API from Jupyter — 1 operation(s) for jupyter server rest api.
  name: Jupyter Server REST API
  slug: jupyter-jupyter-server-rest-api-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Kernels API from Jupyter — 4 operation(s) for kernels.
  name: Jupyter Kernels API
  slug: jupyter-kernels-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Kernelspecs API from Jupyter — 1 operation(s) for kernelspecs.
  name: Jupyter Kernelspecs API
  slug: jupyter-kernelspecs-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Me API from Jupyter — 1 operation(s) for me.
  name: Jupyter Me API
  slug: jupyter-me-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Sessions API from Jupyter — 2 operation(s) for sessions.
  name: Jupyter Sessions API
  slug: jupyter-sessions-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Status API from Jupyter — 1 operation(s) for status.
  name: Jupyter Status API
  slug: jupyter-status-api
- baseURL: http://localhost:8888
  baseurl_source: declared
  description: The Terminals API from Jupyter — 2 operation(s) for terminals.
  name: Jupyter Terminals API
  slug: jupyter-terminals-api
artifact_total: 29
collections:
- collection_type: open
  name: Jupyter Server REST Config API
  slug: open-jupyter-config-api
- collection_type: open
  name: Jupyter Server REST Config Contents API
  slug: open-jupyter-contents-api
- collection_type: open
  name: Jupyter Server REST Config Jupyter Server REST API API
  slug: open-jupyter-jupyter-server-rest-api-api
- collection_type: open
  name: Jupyter Server REST Config Kernels API
  slug: open-jupyter-kernels-api
- collection_type: open
  name: Jupyter Server REST Config Kernelspecs API
  slug: open-jupyter-kernelspecs-api
- collection_type: open
  name: Jupyter Server REST Config Me API
  slug: open-jupyter-me-api
- collection_type: open
  name: Jupyter Server REST Config Sessions API
  slug: open-jupyter-sessions-api
- collection_type: open
  name: Jupyter Server REST Config Status API
  slug: open-jupyter-status-api
- collection_type: open
  name: Jupyter Server REST Config Terminals API
  slug: open-jupyter-terminals-api
- collection_type: open
  name: Jupyter Server REST API
  slug: open-jupyter
common:
- group: commercial
  href: https://artifacts.apis.io/jupyter/plans/jupyter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jupyter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jupyter/rate-limits/jupyter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jupyter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jupyter/finops/jupyter-finops.yml
  title: ''
  type: FinOps
  url: finops/jupyter-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/jupyter-server/jupyter_server/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/jupyter-server/jupyter_server/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/jupyter-server/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/jupyter-server/jupyter_server/blob/main/CONTRIBUTING.rst
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/jupyter-server/jupyter_server/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/jupyter/agentic-access/jupyter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jupyter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jupyter/security/jupyter-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jupyter-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jupyter/security/jupyter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupyter-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/project-jupyter
- group: company
  title: ''
  type: Website
  url: https://jupyter.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jupyter.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.jupyter.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jupyter
- group: operate
  title: ''
  type: Community
  url: https://jupyter.org/community
- group: operate
  title: ''
  type: Support
  url: https://discourse.jupyter.org/
- group: auth
  title: ''
  type: Security
  url: https://jupyter.org/security
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ProjectJupyter
- group: commercial
  href: https://artifacts.apis.io/jupyter/terms/jupyter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jupyter-terms-of-service.yml
created: '2024-01-01'
description: Project Jupyter is an open-source initiative that develops the software, open standards, and services for interactive computing across dozens of programming languages. The Jupyter ecosystem includes Jupyter Notebook, JupyterLab, Jupyter Server, JupyterHub, the Jupyter messaging protocol, and supporting client libraries.
finops:
- has_sources: false
  method: generated
  name: Jupyter Finops
  primary_unit: request
  service_category: API
  slug: jupyter-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jupyter.png
layout: provider
modified: '2026-09-16'
name: Jupyter
nav: Providers
network: true
overview: 'Jupyter is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Config API, Contents API, Server REST API, and 9 more. Tagged areas include Data Science, Education, Interactive Computing, Notebooks, and Python.


  The Jupyter catalog on APIs.io includes 1 Spectral governance ruleset.


  Jupyter''s developer surface includes documentation, engineering blog, support, YouTube channel, and 17 more developer resources.'
plans:
- name: Jupyter Plans Pricing
  plan_count: 3
  slug: jupyter-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Jupyter Rate Limits
  slug: jupyter-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Jupyter API Rules
  rule_count: 30
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 2
  slug: jupyter-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 18.4
      score: 12.2
      weight: 0.15
    - against: base
      contribution: 3.57
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.26
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 45.7
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jupyter/jupyter-2026-06-20T183836.png
security:
- kind: domain-security
  name: Jupyter Domain Security
  slug: jupyter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jupyter Vulnerability Disclosure
  slug: jupyter-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jupyter
tags:
- Data Science
- Education
- Interactive Computing
- Notebooks
- Python
- Scientific Computing
- Jupyter
website: https://jupyter.org
---
