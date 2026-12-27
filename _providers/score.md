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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Score Specification (score.yaml) is a declarative, platform-agnostic workload definition format that captures containers, service ports, and resource dependencies in a single file. Reference CLI i
  name: Score Specification
  slug: score-specification
- description: score-compose is the reference Score implementation that translates Score YAML workload specifications into Docker Compose configuration files. It enables local development environments that mirror pr
  name: score-compose
  slug: score-compose
- description: score-k8s is the reference Score implementation that translates Score YAML workload specifications into Kubernetes manifests including Deployments, Services, ConfigMaps, and Secrets. It supports Kuber
  name: score-k8s
  slug: score-k8s
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/score/plans/score-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/score-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/score/rate-limits/score-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/score-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/score/finops/score-finops.yml
  title: ''
  type: FinOps
  url: finops/score-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/score-spec/spec/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/score-spec/spec/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/score-spec/spec/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/score-spec/spec/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/score-spec/spec/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/score-spec/spec/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/score/security/score-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/score-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://score.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/score-spec
- group: docs
  title: ''
  type: Documentation
  url: https://docs.score.dev/
- group: operate
  title: ''
  type: Slack Channel
  url: https://cloud-native.slack.com/archives/C07DN0D1UCW
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/score/refs/heads/main/json-ld/score-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/score/refs/heads/main/vocabulary/score-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://score.dev/index.xml
- group: commercial
  href: https://artifacts.apis.io/score/data-license/score-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/score-data-license.yml
created: '2026-05-02'
description: Score is an open-source, platform-agnostic workload specification developed under the Cloud Native Computing Foundation (CNCF) Sandbox program. It provides a developer-centric YAML specification that enables teams to define application workloads once and deploy them across multiple container platforms including Docker Compose, Kubernetes, and cloud runtimes without environment-specific configuration drift. The score-spec organization provides reference CLI implementations (score-compose and score-k8s) that translate Score YAML into platform-specific manifests, eliminating YAML bloat and reducing cognitive load for platform engineering teams.
examples:
- key_count: 6
  name: Score Basic Workload Example
  slug: score-basic-workload-example
- key_count: 4
  name: Score Compose Output Example
  slug: score-compose-output-example
finops:
- has_sources: false
  method: generated
  name: Score Finops
  primary_unit: request
  service_category: API
  slug: score-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/score.png
jsonld:
- class_count: 44
  name: Score Context
  property_count: 1
  slug: score-context
layout: provider
modified: '2026-05-02'
name: Score
nav: Providers
network: true
overview: 'Score is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Platform Engineering, Cloud-Native, CNCF, Workload Specification, and Kubernetes.


  The Score catalog on APIs.io includes 1 JSON-LD context.


  Score''s developer surface includes documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Score Plans Pricing
  plan_count: 3
  slug: score-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Score Rate Limits
  slug: score-rate-limits
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 8.19
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 18.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 25.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/score/score-2026-06-20T193541.png
security:
- kind: domain-security
  name: Score Domain Security
  slug: score-domain-security
  summary_line: TLSv1.3
slug: score
tags:
- Platform Engineering
- Cloud-Native
- CNCF
- Workload Specification
- Kubernetes
- Docker
- Developer Experience
- Open Source
website: https://score.dev/
---
