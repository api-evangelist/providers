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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Apache Hadoop Agentic Access
  operation_count: 17
  slug: hadoop-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- description: REST API for accessing MapReduce job history and statistics.
  name: MapReduce History Server REST API
  slug: mapreduce-history-server-api
- description: HTTP REST API gateway supporting both webhdfs and httpfs operations for HDFS access.
  name: HttpFS REST API
  slug: httpfs-rest-api
- baseURL: http://host:port/webhdfs/v1/
  baseurl_source: declared
  description: HDFS filesystem REST operations under /webhdfs/v1.
  name: Apache Hadoop WebHDFS API
  slug: hadoop-webhdfs-api
- baseURL: http://host:port/webhdfs/v1/
  baseurl_source: declared
  description: Application listing, submission, and lifecycle.
  name: Apache Hadoop YARN Applications API
  slug: hadoop-yarn-applications-api
- baseURL: http://host:port/webhdfs/v1/
  baseurl_source: declared
  description: Cluster information and metrics.
  name: Apache Hadoop YARN Cluster API
  slug: hadoop-yarn-cluster-api
- baseURL: http://host:port/webhdfs/v1/
  baseurl_source: declared
  description: Cluster node listing and resource updates.
  name: Apache Hadoop YARN Nodes API
  slug: hadoop-yarn-nodes-api
artifact_total: 18
collections:
- collection_type: open
  name: Apache Hadoop REST APIs WebHDFS API
  slug: open-hadoop-webhdfs-api
- collection_type: open
  name: Apache Hadoop REST APIs WebHDFS YARN Applications API
  slug: open-hadoop-yarn-applications-api
- collection_type: open
  name: Apache Hadoop REST APIs WebHDFS YARN Cluster API
  slug: open-hadoop-yarn-cluster-api
- collection_type: open
  name: Apache Hadoop REST APIs WebHDFS YARN Nodes API
  slug: open-hadoop-yarn-nodes-api
- collection_type: open
  name: Apache Hadoop REST APIs
  slug: open-hadoop
common:
- group: commercial
  href: https://artifacts.apis.io/hadoop/plans/hadoop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hadoop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hadoop/rate-limits/hadoop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hadoop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hadoop/finops/hadoop-finops.yml
  title: ''
  type: FinOps
  url: finops/hadoop-finops.yml
- group: other
  href: https://artifacts.apis.io/hadoop/capabilities/hadoop-capability-edges.yml
  title: Apache Hadoop Business Capability Map
  type: CapabilityMap
  url: capabilities/hadoop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hadoop/agentic-access/hadoop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hadoop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hadoop/security/hadoop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hadoop-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hadoop/security/hadoop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hadoop-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/hadoop
- group: company
  title: ''
  type: Website
  url: https://hadoop.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://hadoop.apache.org/docs/stable/
- group: start
  title: ''
  type: GettingStarted
  url: https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-common/SingleCluster.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache/hadoop
- group: operate
  title: ''
  type: Community
  url: https://hadoop.apache.org/mailing_lists.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://hadoop.apache.org/releases.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
created: '2024-01-15'
description: Apache Hadoop is an open-source framework for distributed storage and processing of large datasets across clusters of computers using simple programming models. It includes HDFS for distributed storage, YARN for resource management, and MapReduce for parallel data processing.
finops:
- has_sources: false
  method: generated
  name: Apache Hadoop Finops
  primary_unit: request
  service_category: API
  slug: hadoop-finops
  template: true
image: https://hadoop.apache.org/hadoop-logo.jpg
layout: provider
modified: '2026-05-19'
name: Apache Hadoop
nav: Providers
network: true
overview: 'Apache Hadoop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including WebHDFS API, YARN Applications API, YARN Cluster API, and 3 more. Tagged areas include Big Data, Data Processing, Distributed Computing, HDFS, and MapReduce.


  The Apache Hadoop catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Hadoop''s developer surface includes documentation, getting-started guide, changelog, and 12 more developer resources.'
plans:
- name: Apache Hadoop Plans Pricing
  plan_count: 3
  slug: hadoop-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Apache Hadoop Rate Limits
  slug: hadoop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Apache Hadoop API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hadoop-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 41.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hadoop/hadoop-2026-06-20T182452.png
security:
- kind: domain-security
  name: Apache Hadoop Domain Security
  slug: hadoop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Hadoop Vulnerability Disclosure
  slug: hadoop-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hadoop
tags:
- Big Data
- Data Processing
- Distributed Computing
- HDFS
- MapReduce
- Open Source
website: https://hadoop.apache.org/
---
