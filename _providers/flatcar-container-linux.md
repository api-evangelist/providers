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
  try_now: true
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Flatcar Container Linux Agentic Access
  operation_count: 40
  slug: flatcar-container-linux-agentic-access
  summary_line: 40 operations · 17 acting
api_count: 1
apis:
- baseURL: https://nebraska.flatcar-linux.org/api
  baseurl_source: declared
  description: The Activity API from Flatcar Container Linux — 1 operation(s) for activity.
  name: Flatcar Container Linux Activity API
  slug: flatcar-container-linux-activity-api
- baseURL: https://nebraska.flatcar-linux.org/api
  baseurl_source: declared
  description: The Apps API from Flatcar Container Linux — 17 operation(s) for apps.
  name: Flatcar Container Linux Apps API
  slug: flatcar-container-linux-apps-api
- baseURL: https://nebraska.flatcar-linux.org/api
  baseurl_source: declared
  description: The Channels API from Flatcar Container Linux — 2 operation(s) for channels.
  name: Flatcar Container Linux Channels API
  slug: flatcar-container-linux-channels-api
- baseURL: https://nebraska.flatcar-linux.org/api
  baseurl_source: declared
  description: The Config API from Flatcar Container Linux — 1 operation(s) for config.
  name: Flatcar Container Linux Config API
  slug: flatcar-container-linux-config-api
- baseURL: https://nebraska.flatcar-linux.org/api
  baseurl_source: declared
  description: The Health API from Flatcar Container Linux — 1 operation(s) for health.
  name: Flatcar Container Linux Health API
  slug: flatcar-container-linux-health-api
- baseURL: https://nebraska.flatcar-linux.org/api
  baseurl_source: declared
  description: The Instances API from Flatcar Container Linux — 1 operation(s) for instances.
  name: Flatcar Container Linux Instances API
  slug: flatcar-container-linux-instances-api
- baseURL: https://nebraska.flatcar-linux.org/api
  baseurl_source: declared
  description: The Login API from Flatcar Container Linux — 3 operation(s) for login.
  name: Flatcar Container Linux Login API
  slug: flatcar-container-linux-login-api
- baseURL: https://nebraska.flatcar-linux.org/api
  baseurl_source: declared
  description: The Update API from Flatcar Container Linux — 1 operation(s) for update.
  name: Flatcar Container Linux Update API
  slug: flatcar-container-linux-update-api
artifact_total: 24
collections:
- collection_type: open
  name: Nebraska Activity API
  slug: open-flatcar-container-linux-activity-api
- collection_type: open
  name: Nebraska Activity Apps API
  slug: open-flatcar-container-linux-apps-api
- collection_type: open
  name: Nebraska Activity Channels API
  slug: open-flatcar-container-linux-channels-api
- collection_type: open
  name: Nebraska Activity Config API
  slug: open-flatcar-container-linux-config-api
- collection_type: open
  name: Nebraska Activity Health API
  slug: open-flatcar-container-linux-health-api
- collection_type: open
  name: Nebraska Activity Instances API
  slug: open-flatcar-container-linux-instances-api
- collection_type: open
  name: Nebraska Activity Login API
  slug: open-flatcar-container-linux-login-api
- collection_type: open
  name: Nebraska Activity Update API
  slug: open-flatcar-container-linux-update-api
- collection_type: open
  name: Nebraska
  slug: open-nebraska-update-api
common:
- group: commercial
  href: https://artifacts.apis.io/flatcar-container-linux/plans/flatcar-container-linux-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flatcar-container-linux-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flatcar-container-linux/rate-limits/flatcar-container-linux-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flatcar-container-linux-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flatcar-container-linux/finops/flatcar-container-linux-finops.yml
  title: ''
  type: FinOps
  url: finops/flatcar-container-linux-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/flatcar/nebraska/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/flatcar/nebraska/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/flatcar/nebraska/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/flatcar/nebraska/blob/main/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/flatcar/nebraska/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/flatcar/nebraska/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/flatcar-container-linux/agentic-access/flatcar-container-linux-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flatcar-container-linux-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flatcar-container-linux/security/flatcar-container-linux-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flatcar-container-linux-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flatcar-container-linux/authentication/flatcar-container-linux-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flatcar-container-linux-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.flatcar.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.flatcar.org/docs/latest/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flatcar
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/flatcar/flatcar
- group: other
  title: ''
  type: NebraskaSource
  url: https://github.com/flatcar/nebraska
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.flatcar.org/releases/
- group: operate
  title: ''
  type: Community
  url: https://www.flatcar.org/community/
- group: company
  title: ''
  type: Blog
  url: https://www.flatcar.org/blog/index.xml
- group: commercial
  href: https://artifacts.apis.io/flatcar-container-linux/data-license/flatcar-container-linux-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flatcar-container-linux-data-license.yml
created: '2026-03-16'
description: Flatcar Container Linux is a CNCF incubating minimal, immutable Linux distribution designed for running containers. It provides automatic atomic updates through the Nebraska update server, ensuring nodes stay secure and consistent. Flatcar supports Kubernetes deployments on bare metal, cloud, and virtual environments with a focus on security and operational simplicity.
finops:
- has_sources: false
  method: generated
  name: Flatcar Container Linux Finops
  primary_unit: request
  service_category: API
  slug: flatcar-container-linux-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flatcar-container-linux.png
layout: provider
modified: '2026-05-19'
name: Flatcar Container Linux
nav: Providers
network: true
overview: 'Flatcar Container Linux publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activity API, Apps API, Channels API, and 5 more. Tagged areas include Cloud-Native, Containers, Immutable Infrastructure, Incubating, and Linux.


  The Flatcar Container Linux catalog on APIs.io includes 1 Spectral governance ruleset.


  Flatcar Container Linux''s developer surface includes authentication, documentation, release notes, engineering blog, and 17 more developer resources.'
plans:
- name: Flatcar Container Linux Plans Pricing
  plan_count: 3
  slug: flatcar-container-linux-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Flatcar Container Linux Rate Limits
  slug: flatcar-container-linux-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Flatcar Container Linux API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 10
  slug: flatcar-container-linux-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: base
      contribution: 6.77
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flatcar-container-linux/flatcar-container-linux-2026-06-20T181304.png
security:
- kind: authentication
  name: Flatcar Container Linux Authentication
  slug: flatcar-container-linux-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Flatcar Container Linux Domain Security
  slug: flatcar-container-linux-domain-security
  summary_line: TLSv1.3 · HSTS
slug: flatcar-container-linux
tags:
- Cloud-Native
- Containers
- Immutable Infrastructure
- Incubating
- Linux
- Operating System
website: https://www.flatcar.org
---
