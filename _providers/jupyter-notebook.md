---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 6
  name: Jupyter Notebook Agentic Access
  operation_count: 70
  slug: jupyter-notebook-agentic-access
  summary_line: 70 operations · 40 acting · 6 human-in-the-loop
api_count: 3
apis:
- baseURL: ws://localhost:8888
  baseurl_source: declared
  description: WebSocket-based messaging protocol for communication between Jupyter clients and computational kernels. Supports code execution, introspection, completion, and rich output over shell, IOPub, stdin, an
  name: Jupyter Kernel Messaging Protocol
  slug: jupyter-kernel-messaging
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Token verification and authorization checks.
  name: Jupyter Notebook Authorization API
  slug: jupyter-notebook-authorization-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Server configuration section management.
  name: Jupyter Notebook Config API
  slug: jupyter-notebook-config-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: File and directory management including notebooks, files, directories, and checkpoints.
  name: Jupyter Notebook Contents API
  slug: jupyter-notebook-contents-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: General gateway information.
  name: Jupyter Notebook General API
  slug: jupyter-notebook-general-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Group management for organizing users.
  name: Jupyter Notebook Groups API
  slug: jupyter-notebook-groups-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Hub lifecycle management.
  name: Jupyter Notebook Hub API
  slug: jupyter-notebook-hub-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Kernel lifecycle management on the gateway. The gateway may enforce kernel limits and seed kernels.
  name: Jupyter Notebook Kernels API
  slug: jupyter-notebook-kernels-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Kernel specification listing and retrieval.
  name: Jupyter Notebook Kernelspecs API
  slug: jupyter-notebook-kernelspecs-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Configurable HTTP proxy routing table management.
  name: Jupyter Notebook Proxy API
  slug: jupyter-notebook-proxy-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: The Services API from Jupyter Notebook — 2 operation(s) for services.
  name: Jupyter Notebook Services API
  slug: jupyter-notebook-services-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Session management for associating notebooks with running kernels.
  name: Jupyter Notebook Sessions API
  slug: jupyter-notebook-sessions-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: Terminal session management on the server.
  name: Jupyter Notebook Terminals API
  slug: jupyter-notebook-terminals-api
- baseURL: http://localhost:8888/api
  baseurl_source: declared
  description: User management including creation, deletion, server management, and token management.
  name: Jupyter Notebook Users API
  slug: jupyter-notebook-users-api
artifact_total: 45
asyncapis:
- description: 'The Jupyter Kernel Messaging Protocol defines the WebSocket-based communication between Jupyter clients (notebooks, consoles) and computational kernels. Messages are exchanged over WebSocket channels '
  name: Jupyter Kernel Messaging Protocol
  slug: jupyter-kernel-messaging-asyncapi
collections:
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway API
  slug: open-jupyter-kernel-gateway-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization API
  slug: open-jupyter-notebook-authorization-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Config API
  slug: open-jupyter-notebook-config-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Contents API
  slug: open-jupyter-notebook-contents-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization General API
  slug: open-jupyter-notebook-general-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Groups API
  slug: open-jupyter-notebook-groups-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Hub API
  slug: open-jupyter-notebook-hub-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Kernels API
  slug: open-jupyter-notebook-kernels-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Kernelspecs API
  slug: open-jupyter-notebook-kernelspecs-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Proxy API
  slug: open-jupyter-notebook-proxy-api
- collection_type: open
  name: Jupyter Notebook REST API
  slug: open-jupyter-notebook-rest-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Services API
  slug: open-jupyter-notebook-services-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Sessions API
  slug: open-jupyter-notebook-sessions-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Terminals API
  slug: open-jupyter-notebook-terminals-api
- collection_type: open
  name: Jupyter Notebook Jupyter Kernel Gateway Authorization Users API
  slug: open-jupyter-notebook-users-api
- collection_type: open
  name: Jupyter Notebook JupyterHub REST API
  slug: open-jupyterhub-rest-api
common:
- group: commercial
  href: https://artifacts.apis.io/jupyter-notebook/plans/jupyter-notebook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jupyter-notebook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jupyter-notebook/rate-limits/jupyter-notebook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jupyter-notebook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jupyter-notebook/finops/jupyter-notebook-finops.yml
  title: ''
  type: FinOps
  url: finops/jupyter-notebook-finops.yml
- group: other
  href: https://artifacts.apis.io/jupyter-notebook/capabilities/jupyter-notebook-capability-edges.yml
  title: Jupyter Notebook Business Capability Map
  type: CapabilityMap
  url: capabilities/jupyter-notebook-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/jupyter/jupyter_client/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/jupyter/jupyter_client/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/jupyter/jupyter_client/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/jupyter/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/jupyter/jupyter_client/blob/main/CONTRIBUTING.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/jupyter/jupyter_client/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/jupyter-notebook/agentic-access/jupyter-notebook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jupyter-notebook-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jupyter-notebook/security/jupyter-notebook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jupyter-notebook-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jupyter-notebook/security/jupyter-notebook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupyter-notebook-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jupyter-notebook/authentication/jupyter-notebook-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jupyter-notebook-authentication.yml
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
  url: https://docs.jupyter.org/en/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jupyter.org/en/latest/start/index.html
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
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/jupyter-notebook
created: '2024-01-15'
description: Jupyter Notebook is the original open-source web application for creating and sharing computational documents that contain live code, equations, visualizations, and narrative text. The Jupyter Notebook server exposes a REST API for managing notebooks, files, kernels, sessions, and terminals, and uses the WebSocket-based Jupyter messaging protocol to communicate with kernels.
finops:
- has_sources: true
  method: generated
  name: Jupyter Notebook Finops
  primary_unit: ''
  service_category: Open-Source Data Science / Notebooks
  slug: jupyter-notebook-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jupyter-notebook.png
json_schemas:
- name: Jupyter Contents Model
  property_count: 12
  slug: jupyter-contents-model
- name: Jupyter Kernel Message
  property_count: 6
  slug: jupyter-kernel-message
- name: Jupyter Kernel Specification
  property_count: 3
  slug: jupyter-kernel-spec
- name: Jupyter Notebook Document
  property_count: 4
  slug: jupyter-notebook-document
jsonld:
- class_count: 3
  name: Jupyter Notebook Context
  property_count: 44
  slug: jupyter-notebook-context
layout: provider
modified: '2026-09-16'
name: Jupyter Notebook
nav: Providers
network: true
overview: 'Jupyter Notebook publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Jupyter Kernel Messaging Protocol, Authorization API, Config API, and 11 more. Tagged areas include Data Science, Interactive Computing, Jupyter, Machine Learning, and Notebooks.


  The Jupyter Notebook catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Jupyter Notebook''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, YouTube channel, Stack Overflow tag, and 18 more developer resources.'
plans:
- name: Jupyter Notebook Plans Pricing
  plan_count: 1
  slug: jupyter-notebook-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Jupyter Notebook Rate Limits
  slug: jupyter-notebook-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Jupyter Notebook — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 5
  slug: jupyter-notebook-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Jupyter Notebook — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: jupyter-notebook-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: base
      contribution: 2.74
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.48
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.5
    catalog_earned_first_party: 0.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 66.4
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 65.0
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jupyter-notebook/jupyter-notebook-2026-06-20T183838.png
security:
- kind: authentication
  name: Jupyter Notebook Authentication
  slug: jupyter-notebook-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Jupyter Notebook Domain Security
  slug: jupyter-notebook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jupyter Notebook Vulnerability Disclosure
  slug: jupyter-notebook-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jupyter-notebook
tags:
- Data Science
- Interactive Computing
- Jupyter
- Machine Learning
- Notebooks
- Python
- Real-Time
website: https://jupyter.org
---
