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
    agent_skills: partial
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: JupyterLab Agentic Access
  operation_count: 12
  slug: jupyterlab-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- description: JavaScript and TypeScript API used to build JupyterLab extensions and plugins. JupyterLab is composed of plugins that consume and provide services on the front-end application object.
  name: JupyterLab Extension API
  slug: jupyterlab-extension-api
- baseURL: http://localhost:8888/lab/api
  baseurl_source: declared
  description: Third-party license reports for installed extensions.
  name: JupyterLab Licenses API
  slug: jupyterlab-licenses-api
- baseURL: http://localhost:8888/lab/api
  baseurl_source: declared
  description: Extension manager listing data (allowed and blocked extensions).
  name: JupyterLab Listings API
  slug: jupyterlab-listings-api
- baseURL: http://localhost:8888/lab/api
  baseurl_source: declared
  description: User-defined settings for JupyterLab plugins.
  name: JupyterLab Settings API
  slug: jupyterlab-settings-api
- baseURL: http://localhost:8888/lab/api
  baseurl_source: declared
  description: Static theme files served to the browser.
  name: JupyterLab Themes API
  slug: jupyterlab-themes-api
- baseURL: http://localhost:8888/lab/api
  baseurl_source: declared
  description: Locale translation bundles.
  name: JupyterLab Translations API
  slug: jupyterlab-translations-api
- baseURL: http://localhost:8888/lab/api
  baseurl_source: declared
  description: JupyterLab user workspaces.
  name: JupyterLab Workspaces API
  slug: jupyterlab-workspaces-api
artifact_total: 25
collections:
- collection_type: open
  name: JupyterLab Server REST Licenses API
  slug: open-jupyterlab-licenses-api
- collection_type: open
  name: JupyterLab Server REST Licenses Listings API
  slug: open-jupyterlab-listings-api
- collection_type: open
  name: JupyterLab Server REST API
  slug: open-jupyterlab-server-rest-api
- collection_type: open
  name: JupyterLab Server REST Licenses Settings API
  slug: open-jupyterlab-settings-api
- collection_type: open
  name: JupyterLab Server REST Licenses Themes API
  slug: open-jupyterlab-themes-api
- collection_type: open
  name: JupyterLab Server REST Licenses Translations API
  slug: open-jupyterlab-translations-api
- collection_type: open
  name: JupyterLab Server REST Licenses Workspaces API
  slug: open-jupyterlab-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/jupyterlab/plans/jupyterlab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jupyterlab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jupyterlab/rate-limits/jupyterlab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jupyterlab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jupyterlab/finops/jupyterlab-finops.yml
  title: ''
  type: FinOps
  url: finops/jupyterlab-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/jupyterlab/jupyterlab/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/jupyterlab/jupyterlab/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/jupyterlab/.github/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/jupyterlab/jupyterlab/blob/main/CONTRIBUTING.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/jupyterlab/jupyterlab/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/jupyterlab/agentic-access/jupyterlab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jupyterlab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jupyterlab/security/jupyterlab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jupyterlab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jupyterlab/security/jupyterlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jupyterlab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jupyterlab/authentication/jupyterlab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jupyterlab-authentication.yml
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
  url: https://jupyterlab.readthedocs.io/en/stable/
- group: start
  title: ''
  type: GettingStarted
  url: https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html
- group: other
  title: ''
  type: Installation
  url: https://jupyterlab.readthedocs.io/en/stable/getting_started/installation.html
- group: docs
  title: ''
  type: UserGuide
  url: https://jupyterlab.readthedocs.io/en/stable/user/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jupyterlab
- group: other
  title: ''
  type: Repository
  url: https://github.com/jupyterlab/jupyterlab
- group: company
  title: ''
  type: Blog
  url: https://blog.jupyter.org/
- group: operate
  title: ''
  type: Community
  url: https://jupyter.org/community
- group: build
  title: ''
  type: CodeOfConduct
  url: https://jupyter.org/governance/conduct/code_of_conduct.html
- group: commercial
  href: https://artifacts.apis.io/jupyterlab/terms/jupyterlab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jupyterlab-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/jupyterlab/data-license/jupyterlab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jupyterlab-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jupyterlab/plugin-playground
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jupyterlab/jupyter-ai-lite
created: '2024-01-01'
description: JupyterLab is the next-generation web-based interactive development environment for notebooks, code, and data. It is served by Jupyter Server and ships with JupyterLab Server, which provides REST APIs for user-defined settings, workspaces, themes, translations, and license reports, alongside the JavaScript and TypeScript extension API used to build JupyterLab plugins.
finops:
- has_sources: false
  method: generated
  name: JupyterLab Finops
  primary_unit: request
  service_category: API
  slug: jupyterlab-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jupyterlab.png
json_schemas:
- name: JupyterLab Plugin Setting
  property_count: 7
  slug: jupyterlab-setting
- name: JupyterLab Workspace
  property_count: 2
  slug: jupyterlab-workspace
jsonld:
- class_count: 6
  name: Jupyterlab Context
  property_count: 0
  slug: jupyterlab-context
layout: provider
modified: '2026-05-19'
name: JupyterLab
nav: Providers
network: true
overview: 'JupyterLab publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Licenses API, Listings API, Settings API, and 4 more. Tagged areas include Data Science, Developer Tools, Extensions, IDE, and Interactive Computing.


  The JupyterLab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JupyterLab''s developer surface includes authentication, documentation, getting-started guide, engineering blog, and 23 more developer resources.'
plans:
- name: JupyterLab Plans Pricing
  plan_count: 3
  slug: jupyterlab-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: JupyterLab Rate Limits
  slug: jupyterlab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: JupyterLab — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: jupyterlab-jsonschema-spectral-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: base
      contribution: 2.47
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.16
  coverage:
    artifact_dirs: 21
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 62.6
    developer_ergonomics: 52.8
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jupyterlab/jupyterlab-2026-06-20T183842.png
security:
- kind: authentication
  name: JupyterLab Authentication
  slug: jupyterlab-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: JupyterLab Domain Security
  slug: jupyterlab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JupyterLab Vulnerability Disclosure
  slug: jupyterlab-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jupyterlab
tags:
- Data Science
- Developer Tools
- Extensions
- IDE
- Interactive Computing
- Notebooks
- Python
website: https://jupyter.org
---
