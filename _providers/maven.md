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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Maven Agentic Access
  operation_count: 8
  slug: maven-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 2
apis:
- baseURL: https://central.sonatype.com/api/v1/publisher
  baseurl_source: contract
  description: The Deployment API from Maven — 5 operation(s) for deployment.
  name: Maven Deployment API
  slug: maven-deployment-api
- baseURL: https://search.maven.org/solrsearch
  baseurl_source: declared
  description: The Download API from Maven — 1 operation(s) for download.
  name: Maven Download API
  slug: maven-download-api
- baseURL: https://search.maven.org/solrsearch
  baseurl_source: declared
  description: The Search API from Maven — 1 operation(s) for search.
  name: Maven Search API
  slug: maven-search-api
artifact_total: 16
collections:
- collection_type: open
  name: Sonatype Central Portal Publishing Deployment API
  slug: open-maven-deployment-api
- collection_type: open
  name: Sonatype Central Portal Publishing Deployment Download API
  slug: open-maven-download-api
- collection_type: open
  name: Sonatype Central Portal Publishing API
  slug: open-maven-portal
- collection_type: open
  name: Sonatype Central Portal Publishing Deployment Search API
  slug: open-maven-search-api
- collection_type: open
  name: Maven Central Search API
  slug: open-maven-search
common:
- group: commercial
  href: https://artifacts.apis.io/maven/plans/maven-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maven-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maven/rate-limits/maven-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maven-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maven/finops/maven-finops.yml
  title: ''
  type: FinOps
  url: finops/maven-finops.yml
- group: other
  href: https://artifacts.apis.io/maven/capabilities/maven-capability-edges.yml
  title: Maven Business Capability Map
  type: CapabilityMap
  url: capabilities/maven-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/maven/agentic-access/maven-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maven-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/maven/security/maven-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maven-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maven/security/maven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maven-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/maven/authentication/maven-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maven-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maven-hq
- group: company
  title: ''
  type: Website
  url: https://maven.apache.org
- group: docs
  title: ''
  type: Documentation
  url: https://maven.apache.org/guides/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/maven
- group: operate
  title: ''
  type: Support
  url: https://maven.apache.org/mailing-lists.html
created: '2024-01-01'
description: Apache Maven is a software project management and build automation tool used primarily for Java projects. Maven Central is the default artifact repository for Maven, and Sonatype provides REST APIs for searching and publishing artifacts to Maven Central.
finops:
- has_sources: false
  method: generated
  name: Maven Finops
  primary_unit: request
  service_category: API
  slug: maven-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maven.png
layout: provider
modified: '2026-05-19'
name: Maven
nav: Providers
network: true
overview: 'Maven publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Deployment API, Download API, and Search API. Tagged areas include Artifacts, Build Tools, Developer Tools, Java, and Maven.


  The Maven catalog on APIs.io includes 1 Spectral governance ruleset.


  Maven''s developer surface includes authentication, documentation, support, and 10 more developer resources.'
plans:
- name: Maven Plans Pricing
  plan_count: 3
  slug: maven-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Maven Rate Limits
  slug: maven-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Maven API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: maven-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.2
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maven/maven-2026-06-20T185043.png
security:
- kind: authentication
  name: Maven Authentication
  slug: maven-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Maven Domain Security
  slug: maven-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Maven Vulnerability Disclosure
  slug: maven-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: maven
tags:
- Artifacts
- Build Tools
- Developer Tools
- Java
- Maven
- Package Management
- Repository
website: https://maven.apache.org
---
