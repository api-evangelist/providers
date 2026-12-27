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
    delegated_identity: documented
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
    pagination_ratio: na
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
  score: 21.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 4
  name: JupyterHub Agentic Access
  operation_count: 35
  slug: jupyterhub-agentic-access
  summary_line: 35 operations · 21 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: User activity reporting.
  name: JupyterHub Activity API
  slug: jupyterhub-activity-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: Administrative operations.
  name: JupyterHub Admin API
  slug: jupyterhub-admin-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: Token and cookie verification.
  name: JupyterHub Authorizations API
  slug: jupyterhub-authorizations-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: Hub identity and information.
  name: JupyterHub General API
  slug: jupyterhub-general-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: User group management.
  name: JupyterHub Groups API
  slug: jupyterhub-groups-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: Configurable HTTP proxy management.
  name: JupyterHub Proxy API
  slug: jupyterhub-proxy-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: Single-user server lifecycle.
  name: JupyterHub Servers API
  slug: jupyterhub-servers-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: Hub-managed services.
  name: JupyterHub Services API
  slug: jupyterhub-services-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: API token management for users.
  name: JupyterHub Tokens API
  slug: jupyterhub-tokens-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: User account management.
  name: JupyterHub Users API
  slug: jupyterhub-users-api
- baseURL: http://localhost:8000/hub/api
  baseurl_source: declared
  description: OAuth2 authorization endpoints.
  name: JupyterHub O Auth2 API
  slug: jupyterhub-oauth2-api
artifact_total: 36
collections:
- collection_type: open
  name: JupyterHub REST Activity API
  slug: open-jupyterhub-activity-api
- collection_type: open
  name: JupyterHub REST Activity Admin API
  slug: open-jupyterhub-admin-api
- collection_type: open
  name: JupyterHub REST Activity Authorizations API
  slug: open-jupyterhub-authorizations-api
- collection_type: open
  name: JupyterHub REST Activity General API
  slug: open-jupyterhub-general-api
- collection_type: open
  name: JupyterHub REST Activity Groups API
  slug: open-jupyterhub-groups-api
- collection_type: open
  name: JupyterHub REST Activity OAuth2 API
  slug: open-jupyterhub-oauth2-api
- collection_type: open
  name: JupyterHub REST Activity Proxy API
  slug: open-jupyterhub-proxy-api
- collection_type: open
  name: JupyterHub REST API
  slug: open-jupyterhub-rest-api
- collection_type: open
  name: JupyterHub REST Activity Servers API
  slug: open-jupyterhub-servers-api
- collection_type: open
  name: JupyterHub REST Activity Services API
  slug: open-jupyterhub-services-api
- collection_type: open
  name: JupyterHub REST Activity Tokens API
  slug: open-jupyterhub-tokens-api
- collection_type: open
  name: JupyterHub REST Activity Users API
  slug: open-jupyterhub-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/jupyterhub/plans/jupyterhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jupyterhub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jupyterhub/rate-limits/jupyterhub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jupyterhub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jupyterhub/finops/jupyterhub-finops.yml
  title: ''
  type: FinOps
  url: finops/jupyterhub-finops.yml
- group: other
  href: https://artifacts.apis.io/jupyterhub/capabilities/jupyterhub-capability-edges.yml
  title: JupyterHub Business Capability Map
  type: CapabilityMap
  url: capabilities/jupyterhub-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/jupyterhub/jupyterhub/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/jupyterhub/jupyterhub/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/jupyterhub/jupyterhub/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/jupyterhub/jupyterhub/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/jupyterhub/agentic-access/jupyterhub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jupyterhub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jupyterhub/security/jupyterhub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jupyterhub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jupyterhub/security/jupyterhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupyterhub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jupyterhub/authentication/jupyterhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jupyterhub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jupyterhub/scopes/jupyterhub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jupyterhub-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/project-jupyter
- group: company
  title: ''
  type: Website
  url: https://jupyter.org/hub
- group: docs
  title: ''
  type: Documentation
  url: https://jupyterhub.readthedocs.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://jupyterhub.readthedocs.io/en/stable/tutorial/quickstart.html
- group: other
  title: ''
  type: Installation
  url: https://jupyterhub.readthedocs.io/en/stable/installation-guide.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jupyterhub
- group: other
  title: ''
  type: Repository
  url: https://github.com/jupyterhub/jupyterhub
- group: operate
  title: ''
  type: Community
  url: https://discourse.jupyter.org/c/jupyterhub
- group: commercial
  title: ''
  type: License
  url: https://github.com/jupyterhub/jupyterhub/blob/main/COPYING.md
- group: company
  title: ''
  type: Blog
  url: https://blog.jupyter.org/feed
created: '2024-01-01'
description: JupyterHub is a multi-user server for Jupyter notebooks. It manages authentication, spawns and proxies multiple instances of the single-user Jupyter notebook server, and exposes a REST API for managing users, groups, services, tokens, and the proxy.
finops:
- has_sources: false
  method: generated
  name: JupyterHub Finops
  primary_unit: request
  service_category: API
  slug: jupyterhub-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jupyterhub.png
json_schemas:
- name: JupyterHub Group
  property_count: 4
  slug: jupyterhub-group
- name: JupyterHub Server
  property_count: 10
  slug: jupyterhub-server
- name: JupyterHub User
  property_count: 9
  slug: jupyterhub-user
jsonld:
- class_count: 9
  name: Jupyterhub Context
  property_count: 0
  slug: jupyterhub-context
layout: provider
modified: '2026-05-19'
name: JupyterHub
nav: Providers
network: true
overview: 'JupyterHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activity API, Admin API, Authorizations API, and 8 more. Tagged areas include Authentication, Data Science, Education, Hub, and Multi-User.


  The JupyterHub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JupyterHub''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 19 more developer resources.'
plans:
- name: JupyterHub Plans Pricing
  plan_count: 3
  slug: jupyterhub-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: JupyterHub Rate Limits
  slug: jupyterhub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: JupyterHub — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: jupyterhub-jsonschema-spectral-rules
scopes:
- name: JupyterHub Scopes
  scope_count: 9
  slug: jupyterhub-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.0
      facet: regulatory
      mean: 18.4
      score: 31.7
      weight: 0.15
    - against: base
      contribution: 3.97
      facet: open_source
      score: 75.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 66.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 75.0
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jupyterhub/jupyterhub-2026-06-20T183841.png
security:
- kind: authentication
  name: JupyterHub Authentication
  slug: jupyterhub-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: JupyterHub Domain Security
  slug: jupyterhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JupyterHub Vulnerability Disclosure
  slug: jupyterhub-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jupyterhub
tags:
- Authentication
- Data Science
- Education
- Hub
- Multi-User
- Notebooks
- OAuth
- Python
website: https://jupyter.org/hub
---
