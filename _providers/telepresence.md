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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://telepresence.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://telepresence.io/blog/rss.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/telepresenceio/telepresence/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/telepresenceio/telepresence/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/telepresenceio/telepresence/blob/release/v2/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/telepresenceio/telepresence/blob/release/v2/CODE-OF-CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/telepresenceio/telepresence/blob/release/v2/docs/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/telepresence/security/telepresence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telepresence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telepresence.io/
- group: docs
  title: ''
  type: Documentation
  url: https://telepresence.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/telepresenceio
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/telepresenceio/telepresence
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/telepresenceio/telepresence/blob/main/CHANGELOG.yml
- group: commercial
  title: ''
  type: License
  url: https://github.com/telepresenceio/telepresence/blob/main/LICENSE
- group: build
  title: ''
  type: Code of Conduct
  url: https://github.com/telepresenceio/telepresence/blob/main/CODE-OF-CONDUCT.md
- group: auth
  title: ''
  type: Security
  url: https://github.com/telepresenceio/telepresence/blob/main/SECURITY.md
- group: build
  title: ''
  type: SDKs
  url: https://github.com/telepresenceio/telepresence
description: Telepresence is a Cloud Native Computing Foundation (CNCF) Sandbox open source tool that enables fast local development for Kubernetes and OpenShift microservices. It creates a bidirectional network bridge between a developer's local machine and a remote Kubernetes cluster, allowing services to run locally while connecting to remote dependencies. Originally created by Ambassador Labs, Telepresence lets developers intercept traffic destined for specific cluster workloads and route it to their local environment for testing and debugging.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telepresence.png
jsonld:
- class_count: 3
  name: Telepresence Context
  property_count: 5
  slug: telepresence-context
layout: provider
modified: '2026-10-06'
name: Telepresence
nav: Providers
network: true
overview: 'Telepresence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CNCF, Developer Tools, Kubernetes, Local Development, and Microservices.


  The Telepresence catalog on APIs.io includes 1 JSON-LD context.


  Telepresence''s developer surface includes engineering blog, documentation, changelog, and 14 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 8.89
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 11.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 100.0
  previous_composite: 19.5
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
screenshot: https://apis.io/screenshots/telepresence/telepresence-2026-06-20T195041.png
security:
- kind: domain-security
  name: Telepresence Domain Security
  slug: telepresence-domain-security
  summary_line: TLSv1.3 · HSTS
slug: telepresence
tags:
- CNCF
- Developer Tools
- Kubernetes
- Local Development
- Microservices
- Open Source
website: https://telepresence.io/
---
