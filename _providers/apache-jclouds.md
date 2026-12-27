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
api_count: 2
apis:
- description: The jclouds Compute API provides a unified Java interface for managing virtual machine instances, images, hardware profiles, and networking across 30+ cloud providers including AWS EC2, Azure Compute,
  name: Apache Jclouds Compute API
  slug: compute-api
- description: The jclouds BlobStore API provides a unified Java interface for object storage operations across AWS S3, Azure Blob Storage, GCP Cloud Storage, Rackspace Cloud Files, and OpenStack Swift.
  name: Apache Jclouds BlobStore API
  slug: blobstore-api
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/apache-jclouds/plans/apache-jclouds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-jclouds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-jclouds/rate-limits/apache-jclouds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-jclouds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-jclouds/finops/apache-jclouds-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-jclouds-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/jclouds/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/apache-jclouds/security/apache-jclouds-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-jclouds-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-jclouds/security/apache-jclouds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-jclouds-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/jclouds
- group: docs
  title: ''
  type: Documentation
  url: https://jclouds.apache.org/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://jclouds.apache.org/start/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: design
  title: ''
  type: Versioning
  url: https://jclouds.apache.org/releasenotes/
- group: build
  title: ''
  type: SDKs
  url: https://search.maven.org/search?q=g:org.apache.jclouds
- group: company
  title: ''
  type: Blog
  url: https://jclouds.apache.org/releasenotes/atom.xml
created: '2026-03-16'
description: Apache jclouds is an open-source multi-cloud toolkit for the Java platform that provides a portable abstraction for cloud APIs. It supports over 30 cloud providers including AWS, Azure, GCP, Rackspace, and OpenStack for compute, blobstore, and DNS operations.
features:
- description: Write cloud code once and run it across 30+ providers without modification.
  name: Multi-Cloud Portability
- description: Unified API for VM lifecycle management across all supported cloud providers.
  name: Compute API
- description: Unified object storage API across AWS S3, Azure, GCP, and OpenStack Swift.
  name: BlobStore API
- description: Provider-specific APIs available alongside portable abstractions.
  name: Provider Abstraction
- description: Asynchronous operations using Java Futures for non-blocking cloud calls.
  name: Async Support
finops:
- has_sources: false
  method: generated
  name: Apache Jclouds Finops
  primary_unit: request
  service_category: API
  slug: apache-jclouds-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-jclouds.png
integrations:
- description: Full compute and object storage support for Amazon Web Services.
  name: AWS EC2 and S3
- description: Azure Compute and Blob Storage integration.
  name: Microsoft Azure
- description: GCP Compute Engine and Cloud Storage integration.
  name: Google Cloud Platform
- description: Full OpenStack Nova compute and Swift object storage support.
  name: OpenStack
- description: DigitalOcean Droplets and Spaces support via jclouds provider.
  name: DigitalOcean
layout: provider
modified: '2026-04-19'
name: Apache Jclouds
nav: Providers
network: true
overview: 'Apache Jclouds is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Abstraction Layer, Cloud, Java, Multi-Cloud, and Open Source.


  Apache Jclouds'' developer surface includes documentation, getting-started guide, engineering blog, and 13 more developer resources.'
plans:
- name: Apache Jclouds Plans Pricing
  plan_count: 3
  slug: apache-jclouds-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Apache Jclouds Rate Limits
  slug: apache-jclouds-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 19.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 20.0
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-jclouds/apache-jclouds-2026-06-20T172111.png
security:
- kind: domain-security
  name: Apache Jclouds Domain Security
  slug: apache-jclouds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Jclouds Vulnerability Disclosure
  slug: apache-jclouds-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-jclouds
tags:
- Abstraction Layer
- Cloud
- Java
- Multi-Cloud
- Open Source
use_cases:
- description: Deploy applications across multiple cloud providers with a single codebase.
  name: Multi-Cloud Deployments
- description: Migrate workloads between cloud providers using portable APIs.
  name: Cloud Migration
- description: Switch cloud providers transparently based on pricing or availability.
  name: Cloud Cost Optimization
website: https://www.apache.org/
---
