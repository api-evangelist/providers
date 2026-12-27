---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/meshery/meshery/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/meshery/meshery/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/meshery/meshery/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/meshery/meshery/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/meshery/meshery/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/meshery/meshery/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/meshery/security/meshery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meshery-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/meshery
- group: company
  title: ''
  type: Website
  url: https://meshery.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meshery.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.meshery.io/reference
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/meshery/meshery
- group: other
  title: ''
  type: Playground
  url: https://play.meshery.io/
- group: start
  title: ''
  type: Signup
  url: https://meshery.io/playground
- group: company
  title: ''
  type: Blog
  url: https://meshery.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layer5.io/company/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layer5.io/company/legal/privacy
- group: build
  title: ''
  type: Integrations
  url: https://meshery.io/integrations
- group: commercial
  href: https://artifacts.apis.io/meshery/terms/meshery-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meshery-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meshery/privacy/meshery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meshery-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meshery/eligibility/meshery-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meshery-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/meshery/data-license/meshery-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meshery-data-license.yml
created: '2026-04-28'
description: Meshery is the cloud native manager for Kubernetes and cloud native infrastructure. It is an extensible, self-service engineering platform that enables collaborative design, lifecycle and performance management of cloud native applications and infrastructure. Meshery exposes REST and GraphQL APIs for automating multi-cluster operations, design management, performance profiling, and integration with hundreds of CNCF and ecosystem projects.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meshery.png
layout: provider
modified: '2026-04-28'
name: Meshery
nav: Providers
network: true
overview: 'Meshery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, CNCF, Kubernetes, Service Mesh, and Platform Engineering.


  Meshery''s developer surface includes documentation, signup flow, engineering blog, and 19 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    - against: base
      contribution: 7.71
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 22.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 30.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meshery/meshery-2026-06-20T185229.png
security:
- kind: domain-security
  name: Meshery Domain Security
  slug: meshery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meshery
tags:
- Cloud-Native
- CNCF
- Kubernetes
- Service Mesh
- Platform Engineering
- Multi-Cluster
website: https://meshery.io/
---
