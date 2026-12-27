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
- group: auth
  href: https://artifacts.apis.io/jenkins-pipeline/security/jenkins-pipeline-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jenkins-pipeline-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jenkins-pipeline/security/jenkins-pipeline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jenkins-pipeline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jenkins.io/doc/book/pipeline/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jenkins.io/doc/book/pipeline/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jenkins.io/doc/book/pipeline/getting-started/
- group: docs
  title: ''
  type: SyntaxReference
  url: https://www.jenkins.io/doc/book/pipeline/syntax/
- group: docs
  title: ''
  type: StepsReference
  url: https://www.jenkins.io/doc/pipeline/steps/
- group: other
  title: ''
  type: Jenkinsfile
  url: https://www.jenkins.io/doc/book/pipeline/jenkinsfile/
- group: other
  title: ''
  type: BestPractices
  url: https://www.jenkins.io/doc/book/pipeline/pipeline-best-practices/
- group: build
  title: ''
  type: SharedLibraries
  url: https://www.jenkins.io/doc/book/pipeline/shared-libraries/
- group: other
  title: ''
  type: BlueOcean
  url: https://www.jenkins.io/doc/book/blueocean/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/jenkinsci/pipeline-plugin
- group: company
  title: ''
  type: Blog
  url: https://feeds.feedburner.com/ContinuousBlog/
created: '2025-01-01'
description: Jenkins Pipeline is a suite of plugins for the Jenkins automation server that supports implementing and integrating continuous delivery pipelines as code. It provides an extensible domain-specific language (DSL) with two syntax styles - Declarative and Scripted - and core building blocks (agents, stages, steps) for modeling simple-to-complex CI/CD workflows that are versioned with application source code via a Jenkinsfile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jenkins-pipeline.png
layout: provider
modified: '2026-04-28'
name: Jenkins Pipeline
nav: Providers
network: true
overview: 'Jenkins Pipeline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, CI/CD, Continuous Delivery, Continuous Integration, and Declarative Pipeline.


  Jenkins Pipeline''s developer surface includes documentation, getting-started guide, GitHub presence, engineering blog, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.41
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jenkins-pipeline/jenkins-pipeline-2026-06-20T183719.png
security:
- kind: domain-security
  name: Jenkins Pipeline Domain Security
  slug: jenkins-pipeline-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jenkins Pipeline Vulnerability Disclosure
  slug: jenkins-pipeline-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jenkins-pipeline
tags:
- Automation
- CI/CD
- Continuous Delivery
- Continuous Integration
- Declarative Pipeline
- Developer Tools
- DevOps
- Jenkinsfile
- Pipeline as Code
- Scripted Pipeline
website: https://www.jenkins.io/doc/book/pipeline/
---
