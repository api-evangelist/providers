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
  name: Maven Central Agentic Access
  operation_count: 8
  slug: maven-central-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 2
apis:
- baseURL: https://central.sonatype.com/api/v1/publisher
  baseurl_source: contract
  description: The Deployment API from Maven Central — 5 operation(s) for deployment.
  name: Maven Central Deployment API
  slug: maven-central-deployment-api
- baseURL: https://search.maven.org/solrsearch
  baseurl_source: declared
  description: The Download API from Maven Central — 1 operation(s) for download.
  name: Maven Central Download API
  slug: maven-central-download-api
- baseURL: https://search.maven.org/solrsearch
  baseurl_source: declared
  description: The Search API from Maven Central — 1 operation(s) for search.
  name: Maven Central Search API
  slug: maven-central-search-api
artifact_total: 15
collections:
- collection_type: open
  name: Sonatype Central Portal Publishing Deployment API
  slug: open-maven-central-deployment-api
- collection_type: open
  name: Sonatype Central Portal Publishing Deployment Download API
  slug: open-maven-central-download-api
- collection_type: open
  name: Sonatype Central Portal Publishing API
  slug: open-maven-central-portal
- collection_type: open
  name: Sonatype Central Portal Publishing Deployment Search API
  slug: open-maven-central-search-api
- collection_type: open
  name: Maven Central Search API
  slug: open-maven-central-search
common:
- group: commercial
  href: https://artifacts.apis.io/maven-central/plans/maven-central-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maven-central-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maven-central/rate-limits/maven-central-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maven-central-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maven-central/finops/maven-central-finops.yml
  title: ''
  type: FinOps
  url: finops/maven-central-finops.yml
- group: other
  href: https://artifacts.apis.io/maven-central/capabilities/maven-central-capability-edges.yml
  title: Maven Central Business Capability Map
  type: CapabilityMap
  url: capabilities/maven-central-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/maven-central/agentic-access/maven-central-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maven-central-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/maven-central/security/maven-central-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maven-central-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/maven-central/authentication/maven-central-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maven-central-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://central.sonatype.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://central.sonatype.org/publish/publish-guide/
- group: company
  title: ''
  type: Blog
  url: https://blog.sonatype.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.maven.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://central.sonatype.org/publish/terms/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sonatype
- group: operate
  title: ''
  type: Support
  url: https://central.sonatype.org/support/
- group: build
  title: ''
  type: Integrations
  url: https://central.sonatype.com/partners
created: '2024-01-01'
description: Maven Central is the central repository for Java and other JVM-based artifacts, operated by Sonatype. It provides a REST API for searching artifact metadata and a publishing API for deploying open source libraries to the repository.
finops:
- has_sources: false
  method: generated
  name: Maven Central Finops
  primary_unit: request
  service_category: API
  slug: maven-central-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maven-central.png
layout: provider
modified: '2026-05-19'
name: Maven Central
nav: Providers
network: true
overview: 'Maven Central publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Deployment API, Download API, and Search API. Tagged areas include Artifacts, Developer Tools, Java, JVM, and Maven.


  The Maven Central catalog on APIs.io includes 1 Spectral governance ruleset.


  Maven Central''s developer surface includes authentication, developer portal, getting-started guide, engineering blog, support, and 10 more developer resources.'
plans:
- name: Maven Central Plans Pricing
  plan_count: 3
  slug: maven-central-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Maven Central Rate Limits
  slug: maven-central-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Maven Central API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: maven-central-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.52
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
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maven-central/maven-central-2026-06-20T185044.png
security:
- kind: authentication
  name: Maven Central Authentication
  slug: maven-central-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Maven Central Domain Security
  slug: maven-central-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maven-central
tags:
- Artifacts
- Developer Tools
- Java
- JVM
- Maven
- Package Management
- Repository
website: https://central.sonatype.com/
---
