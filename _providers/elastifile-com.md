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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Elastifile Agentic Access
  operation_count: 69
  slug: elastifile-com-agentic-access
  summary_line: 69 operations · 35 acting
api_count: 2
apis:
- baseURL: https://localhost/api/v1
  baseurl_source: spec
  description: Authentication related operations
  name: Elastifile Auth API
  slug: elastifile-com-auth-api
- baseURL: https://localhost/api/v1
  baseurl_source: spec
  description: Projects related operations
  name: Elastifile Projects API
  slug: elastifile-com-projects-api
- baseURL: https://localhost/api/v1
  baseurl_source: spec
  description: Events related operations
  name: Elastifile Projects/<project>/events API
  slug: elastifile-com-projects-project-events-api
- baseURL: https://localhost/api/v1
  baseurl_source: spec
  description: Instances related operations
  name: Elastifile Projects/<project>/instances API
  slug: elastifile-com-projects-project-instances-api
- baseURL: https://localhost/api/v1
  baseurl_source: spec
  description: Operations related
  name: Elastifile Projects/<project>/operation API
  slug: elastifile-com-projects-project-operation-api
- baseURL: https://localhost/api/v1
  baseurl_source: spec
  description: Service Class related operations
  name: Elastifile Projects/<project>/service Class API
  slug: elastifile-com-projects-project-service-class-api
- baseURL: https://localhost/api/v1
  baseurl_source: spec
  description: Snapshots related operations
  name: Elastifile Projects/<project>/snapshots API
  slug: elastifile-com-projects-project-snapshots-api
- baseURL: https://localhost/api/v1
  baseurl_source: spec
  description: Region related operation
  name: Elastifile Regions API
  slug: elastifile-com-regions-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/elastifile-com/agentic-access/elastifile-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elastifile-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/elastifile-com/rules/elastifile-com-rules.yml
  title: ''
  type: Spectral
  url: rules/elastifile-com-rules.yml
- group: design
  href: https://artifacts.apis.io/elastifile-com/vocabulary/elastifile-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elastifile-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/elastifile-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/elastifile-com/data-model/elastifile-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elastifile-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/elastifile-com/conventions/elastifile-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/elastifile-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/elastifile-com/conventions/elastifile-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elastifile-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/elastifile-com/lifecycle/elastifile-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/elastifile-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elastifile-com/lifecycle/elastifile-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/elastifile-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elastifile-com/errors/elastifile-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/elastifile-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/elastifile-com/conformance/elastifile-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elastifile-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/elastifile-com/overlays/elastifile-com-efaas-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/elastifile-com-efaas-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/elastifile-com/hosts/elastifile-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elastifile-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/elastifile-com/integrations/elastifile-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/elastifile-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/elastifile-com/packages/elastifile-com-packages.yml
  title: ''
  type: Packages
  url: packages/elastifile-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://cloud.google.com/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: auth
  title: ''
  type: Security
  url: https://cloud.google.com/security
- group: build
  title: ''
  type: SDKs
  url: https://cloud.google.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://cloud.google.com/products/management
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googlecloudPlatform/
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/docs/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.google.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/filestore/docs/reference/rest
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.google.com/
- group: auth
  href: https://artifacts.apis.io/elastifile-com/authentication/elastifile-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elastifile-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elastifile-com/security/elastifile-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elastifile-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.elastifile.com
created: '2026-12-15'
description: Elastifile was an Israeli enterprise cloud file storage startup, backed by Battery Ventures and Lightspeed Venture Partners, that offered scalable file storage, including a fully managed service on Google Cloud. In July 2019 Google announced an agreement to acquire Elastifile and fold its technology into Google Cloud Filestore. www.elastifile.com now 301-redirects to the Google Cloud Filestore product page, so Elastifile no longer publishes an independent site, developer portal or API.
image: https://cloud.google.com/_static/cloud/images/social-icon-google-cloud-1200-630.png
layout: provider
modified: '2026-12-15'
name: Elastifile
nav: Providers
network: true
overview: 'Elastifile publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Projects API, Projects/<project>/events API, and 5 more. Tagged areas include Company, Cloud Storage, File Storage, Enterprise Storage, and Acquired.


  The Elastifile catalog on APIs.io includes 1 Spectral governance ruleset.


  Elastifile''s developer surface includes pricing, getting-started guide, changelog, engineering blog, API reference, documentation, authentication, and 26 more developer resources.'
plans:
- name: Elastifile Plans Pricing
  plan_count: 0
  slug: elastifile-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Elastifile Rate Limits
  slug: elastifile-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Elastifile API Rules
  rule_count: 28
  severity_counts:
    error: 23
    hint: 0
    info: 2
    warn: 3
  slug: elastifile-com-rules
scopes:
- name: Elastifile Scopes
  scope_count: 0
  slug: elastifile-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.92
      facet: regulatory
      mean: 15.1
      score: 41.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -8.2
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 59.9
    discoverability: 58.9
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Elastifile Authentication
  slug: elastifile-com-authentication
  summary_line: oauth2/http-bearer-jwt · 5 schemes
- kind: domain-security
  name: Elastifile Domain Security
  slug: elastifile-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: elastifile-manage-filesystem-snapshots
  slug: elastifile-com-manage-filesystem-snapshots
  url: https://artifacts.apis.io/elastifile-com/skills/elastifile-com-manage-filesystem-snapshots.md
- name: elastifile-monitor-instance-events
  slug: elastifile-com-monitor-instance-events
  url: https://artifacts.apis.io/elastifile-com/skills/elastifile-com-monitor-instance-events.md
- name: elastifile-provision-file-service-instance
  slug: elastifile-com-provision-file-service-instance
  url: https://artifacts.apis.io/elastifile-com/skills/elastifile-com-provision-file-service-instance.md
slug: elastifile-com
tags:
- Company
- Cloud Storage
- File Storage
- Enterprise Storage
- Acquired
- Google Cloud
website: http://www.elastifile.com
---
