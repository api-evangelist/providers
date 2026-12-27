---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: DagsHub Agentic Access
  operation_count: 26
  slug: dagshub-agentic-access
  summary_line: 26 operations · 8 acting
api_count: 1
apis:
- description: DagsHub's primary REST API mirrors the Gitea API for repositories, issues, pulls, branches, and users, with DagsHub-specific extensions for data, experiments, and annotations. Token-based authenticati
  name: DagsHub REST API
  slug: dagshub-rest-api
- description: Each DagsHub repo provides a hosted MLflow tracking server endpoint. Point `MLFLOW_TRACKING_URI` at the repo's `.mlflow` URL and authenticate with a token.
  name: DagsHub MLflow Tracking Endpoint
  slug: dagshub-mlflow
- description: DagsHub provides a DVC remote and S3-compatible storage endpoint per repo for versioned data and model artifacts.
  name: DagsHub DVC / S3-Compatible Storage
  slug: dagshub-dvc-remote
- baseURL: https://dagshub.com/api/v1
  baseurl_source: declared
  description: The Branches API from DagsHub — 2 operation(s) for branches.
  name: DagsHub Branches API
  slug: dagshub-branches-api
- baseURL: https://dagshub.com/api/v1
  baseurl_source: declared
  description: The Issues API from DagsHub — 3 operation(s) for issues.
  name: DagsHub Issues API
  slug: dagshub-issues-api
- baseURL: https://dagshub.com/api/v1
  baseurl_source: declared
  description: The Orgs API from DagsHub — 2 operation(s) for orgs.
  name: DagsHub Orgs API
  slug: dagshub-orgs-api
- baseURL: https://dagshub.com/api/v1
  baseurl_source: declared
  description: The Repos API from DagsHub — 2 operation(s) for repos.
  name: DagsHub Repos API
  slug: dagshub-repos-api
- baseURL: https://dagshub.com/api/v1
  baseurl_source: declared
  description: The Storage API from DagsHub — 2 operation(s) for storage.
  name: DagsHub Storage API
  slug: dagshub-storage-api
- baseURL: https://dagshub.com/api/v1
  baseurl_source: declared
  description: The User API from DagsHub — 3 operation(s) for user.
  name: DagsHub User API
  slug: dagshub-user-api
- baseURL: https://dagshub.com/api/v1
  baseurl_source: declared
  description: The Users API from DagsHub — 2 operation(s) for users.
  name: DagsHub Users API
  slug: dagshub-users-api
- baseURL: https://dagshub.com/api/v1
  baseurl_source: declared
  description: The Pull Requests API from DagsHub — 2 operation(s) for pull requests.
  name: DagsHub Pull Requests API
  slug: dagshub-pull-requests-api
artifact_total: 27
collections:
- collection_type: open
  name: DagsHub REST Branches API
  slug: open-dagshub-branches-api
- collection_type: open
  name: DagsHub REST Branches Issues API
  slug: open-dagshub-issues-api
- collection_type: open
  name: DagsHub REST Branches Orgs API
  slug: open-dagshub-orgs-api
- collection_type: open
  name: DagsHub REST Branches PullRequests API
  slug: open-dagshub-pullrequests-api
- collection_type: open
  name: DagsHub REST Branches Repos API
  slug: open-dagshub-repos-api
- collection_type: open
  name: DagsHub REST Branches Storage API
  slug: open-dagshub-storage-api
- collection_type: open
  name: DagsHub REST Branches User API
  slug: open-dagshub-user-api
- collection_type: open
  name: DagsHub REST Branches Users API
  slug: open-dagshub-users-api
- collection_type: open
  name: DagsHub REST API
  slug: open-dagshub
common:
- group: other
  href: https://artifacts.apis.io/dagshub/capabilities/dagshub-capability-edges.yml
  title: DagsHub Business Capability Map
  type: CapabilityMap
  url: capabilities/dagshub-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dagshub/agentic-access/dagshub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dagshub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dagshub/security/dagshub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dagshub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dagshub/authentication/dagshub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dagshub-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dagshub
- group: company
  title: ''
  type: Website
  url: https://dagshub.com/
- group: start
  title: ''
  type: Portal
  url: https://dagshub.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://dagshub.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DagsHub
- group: commercial
  href: https://artifacts.apis.io/dagshub/plans/dagshub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dagshub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dagshub/rate-limits/dagshub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dagshub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dagshub/finops/dagshub-finops.yml
  title: ''
  type: FinOps
  url: finops/dagshub-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dagshub.com/blog/feed/
created: '2026-05-08'
description: DagsHub is a GitHub-like platform for ML and data teams that combines code, data (DVC), experiments (MLflow), and labeling. It exposes a Gitea-compatible REST API for repository operations plus DagsHub-specific endpoints for data and experiments.
finops:
- has_sources: true
  method: generated
  name: DagsHub Finops
  primary_unit: ''
  service_category: ML
  slug: dagshub-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dagshub.png
layout: provider
modified: '2026-05-08'
name: DagsHub
nav: Providers
network: true
overview: 'DagsHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Branches API, Issues API, Orgs API, and 8 more. Tagged areas include Machine Learning, MLOps, Data Versioning, Version Control, and MLflow.


  The DagsHub catalog on APIs.io includes 1 Spectral governance ruleset.


  DagsHub''s developer surface includes authentication, developer portal, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: DagsHub Plans Pricing
  plan_count: 1
  slug: dagshub-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: DagsHub Rate Limits
  slug: dagshub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: DagsHub API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: dagshub-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.5
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 26.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dagshub/dagshub-2026-06-20T175441.png
security:
- kind: authentication
  name: DagsHub Authentication
  slug: dagshub-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: DagsHub Domain Security
  slug: dagshub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dagshub
tags:
- Machine Learning
- MLOps
- Data Versioning
- Version Control
- MLflow
website: https://dagshub.com/
---
