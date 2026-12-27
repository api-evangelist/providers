---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: The HTTP/JSON surface of OpenMLDB's optional APIServer module — insert rows into a table, invoke a deployed real-time feature-computation service, run online/offline SQL, read deployment and table met
  name: OpenMLDB APIServer REST API
  slug: 4paradigm-openmldb-apiserver
- description: The Protobuf/brpc service contracts behind an OpenMLDB cluster — TabletServer, NameServer, TaskManager, the data-sync services and the APIServer HTTP bridge — published verbatim in the OpenMLDB source
  name: OpenMLDB Cluster RPC Services
  slug: 4paradigm-openmldb-cluster-rpc
- description: 'The read-only JSON API behind 4Paradigm''s Sage App Store — the model catalogue (62 AI models with version, category and short description), the self-referencing category tree, the solutions list, the '
  name: Sage App Store Catalogue API
  slug: 4paradigm-sage-app-store
- description: PhanthyMotus is 4Paradigm's open-source embodied-AI agent framework. Every hardware driver bundle is a Model Context Protocol server exposing typed cards — sensor, actuator, processor and resource — w
  name: PhanthyMotus Agent Core and Driver MCP Bus
  slug: 4paradigm-phanthymotus
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The account API from 4Paradigm — 3 operation(s) for account.
  name: 4Paradigm Account API
  slug: 4paradigm-account-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The applications API from 4Paradigm — 6 operation(s) for applications.
  name: 4Paradigm Applications API
  slug: 4paradigm-applications-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The competition API from 4Paradigm — 3 operation(s) for competition.
  name: 4Paradigm Competition API
  slug: 4paradigm-competition-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The computeunit API from 4Paradigm — 4 operation(s) for computeunit.
  name: 4Paradigm Computeunit API
  slug: 4paradigm-computeunit-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The computing_resource API from 4Paradigm — 1 operation(s) for computing_resource.
  name: 4Paradigm Computing Resource API
  slug: 4paradigm-computing-resource-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The environments API from 4Paradigm — 2 operation(s) for environments.
  name: 4Paradigm Environments API
  slug: 4paradigm-environments-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The finished API from 4Paradigm — 1 operation(s) for finished.
  name: 4Paradigm Finished API
  slug: 4paradigm-finished-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The images API from 4Paradigm — 6 operation(s) for images.
  name: 4Paradigm Images API
  slug: 4paradigm-images-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The logs API from 4Paradigm — 1 operation(s) for logs.
  name: 4Paradigm Logs API
  slug: 4paradigm-logs-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The releases API from 4Paradigm — 3 operation(s) for releases.
  name: 4Paradigm Releases API
  slug: 4paradigm-releases-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The storage API from 4Paradigm — 3 operation(s) for storage.
  name: 4Paradigm Storage API
  slug: 4paradigm-storage-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The users API from 4Paradigm — 3 operation(s) for users.
  name: 4Paradigm Users API
  slug: 4paradigm-users-api
- baseURL: http://127.0.0.1:8080
  baseurl_source: declared
  description: The App Store API from 4Paradigm — 3 operation(s) for app store.
  name: 4Paradigm App Store API
  slug: 4paradigm-app-store-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/4paradigm/overlays/4paradigm-openaios-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/4paradigm-openaios-platform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/4paradigm/overlays/4paradigm-openaios-platform-internal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/4paradigm-openaios-platform-internal-overlay.yaml
- group: other
  href: https://artifacts.apis.io/4paradigm/overlays/4paradigm-openaios-webterminal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/4paradigm-openaios-webterminal-overlay.yaml
- group: other
  href: https://artifacts.apis.io/4paradigm/overlays/4paradigm-openaios-billing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/4paradigm-openaios-billing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/4paradigm/security/4paradigm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/4paradigm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.4paradigm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openmldb.ai/docs/en/main/
- group: docs
  title: ''
  type: APIReference
  url: https://openmldb.ai/docs/en/main/quickstart/sdk/rest_api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://openmldb.ai/docs/en/main/quickstart/openmldb_quickstart.html
- group: operate
  title: ''
  type: Support
  url: https://openmldb.ai/docs/en/main/about/community.html
- group: company
  title: ''
  type: Blog
  url: https://openmldb.ai/docs/en/main/blog_post/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/4paradigm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.4paradigm.com/other/agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.4paradigm.com/other/privacy.html
- group: build
  href: https://artifacts.apis.io/4paradigm/packages/4paradigm-packages.yml
  title: ''
  type: Packages
  url: packages/4paradigm-packages.yml
- group: build
  href: https://artifacts.apis.io/4paradigm/packages/4paradigm-packages.yml
  title: ''
  type: SDKs
  url: packages/4paradigm-packages.yml
- group: build
  href: https://artifacts.apis.io/4paradigm/cli/4paradigm-cli.yml
  title: ''
  type: CLI
  url: cli/4paradigm-cli.yml
- group: agent
  href: https://artifacts.apis.io/4paradigm/llms/4paradigm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/4paradigm-llms.txt
- group: operate
  href: https://artifacts.apis.io/4paradigm/changelog/4paradigm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/4paradigm-changelog.yml
- group: design
  href: https://artifacts.apis.io/4paradigm/lifecycle/4paradigm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/4paradigm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/4paradigm/conventions/4paradigm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/4paradigm-conventions.yml
- group: design
  href: https://artifacts.apis.io/4paradigm/conformance/4paradigm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/4paradigm-conformance.yml
- group: design
  href: https://artifacts.apis.io/4paradigm/errors/4paradigm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/4paradigm-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/4paradigm/authentication/4paradigm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/4paradigm-authentication.yml
- group: design
  href: https://artifacts.apis.io/4paradigm/data-model/4paradigm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/4paradigm-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/4paradigm/plans/4paradigm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/4paradigm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/4paradigm/rate-limits/4paradigm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/4paradigm-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/4paradigm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/4paradigm/terms/4paradigm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/4paradigm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/4paradigm/privacy/4paradigm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/4paradigm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/4paradigm/eligibility/4paradigm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/4paradigm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/4paradigm/ai-preferences/4paradigm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/4paradigm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/4paradigm/data-license/4paradigm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/4paradigm-data-license.yml
created: '2026-09-05'
description: '4Paradigm (Beijing Fourth Paradigm Intelligent Technology, HKEX 6682) is a Chinese enterprise AI company building decision-making and generative AI platforms — the Sage AIOS AI operating system, Sage HyperCycle ML/CV/OCR, SageGPT and the SageOne AI computing appliances — for banking, insurance, securities, retail, energy, healthcare and manufacturing. Its public, machine-readable API surface is published almost entirely through its open-source community at github.com/4paradigm: OpenMLDB, an Apache-2.0 machine-learning feature database with a documented REST APIServer, Protobuf/brpc cluster services and Java/Python/Go/C++ SDKs; OpenAIOS-Platform (Pineapple), a Kubernetes-based AI development platform that ships OpenAPI 3.0.3 contracts; and PhanthyMotus, an MCP-native embodied-AI agent framework whose hardware drivers are Model Context Protocol servers.'
image: https://www.4paradigm.com/images/logo.png
layout: provider
mcp_servers:
- description: 'PhanthyMotus is 4Paradigm''s open-source embodied-AI agent framework, and it is MCP-native by design: ''one MCP server per device''. Each hardware driver bundle runs as its own MCP server on a fixed loca'
  name: PhanthyMotus driver MCP bus
  slug: phanthymotus-driver-mcp-bus
modified: '2026-09-05'
name: 4Paradigm
nav: Providers
network: true
overview: '4Paradigm publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Applications API, Competition API, and 14 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Feature Store, and Database.


  The 4Paradigm catalog on APIs.io includes 1 Spectral governance ruleset.


  4Paradigm''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, CLI, changelog, and 26 more developer resources.'
plans:
- name: 4Paradigm Plans Pricing
  plan_count: 0
  slug: 4paradigm-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: 4Paradigm Rate Limits
  slug: 4paradigm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: 4Paradigm API Rules
  rule_count: 47
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 8
  slug: 4paradigm-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.79
  coverage:
    artifact_dirs: 32
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 50.1
    developer_ergonomics: 73.8
    discoverability: 68.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 44.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/4paradigm/4paradigm-2026-10-11T092324.png
security:
- kind: authentication
  name: 4Paradigm Authentication
  slug: 4paradigm-authentication
  summary_line: apiKey/openIdConnect/none · 6 schemes
- kind: domain-security
  name: 4Paradigm Domain Security
  slug: 4paradigm-domain-security
  summary_line: TLSv1.2
skill_count: 4
skills:
- name: deploy-openaios-app-from-store
  slug: 4paradigm-deploy-app-from-store
  url: https://artifacts.apis.io/4paradigm/skills/4paradigm-deploy-app-from-store.md
- name: manage-openaios-container-images
  slug: 4paradigm-manage-container-images
  url: https://artifacts.apis.io/4paradigm/skills/4paradigm-manage-container-images.md
- name: provision-openaios-dev-environment
  slug: 4paradigm-provision-dev-environment
  url: https://artifacts.apis.io/4paradigm/skills/4paradigm-provision-dev-environment.md
- name: serve-realtime-features-openmldb
  slug: 4paradigm-serve-realtime-features
  url: https://artifacts.apis.io/4paradigm/skills/4paradigm-serve-realtime-features.md
slug: 4paradigm
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Feature Store
- Database
- Open Source
- MLOps
- Agents
- Robotics
- Kubernetes
website: https://www.4paradigm.com/
---
