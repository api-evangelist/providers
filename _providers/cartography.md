---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 11
apis:
- description: Python tool that ingests infrastructure data from 30+ providers into a Neo4j graph for cross-provider security analysis.
  name: Cartography
  slug: cartography
- description: Cartography intel module that calls AWS APIs (EC2, IAM, S3, RDS, EKS, Lambda, ECS, DynamoDB, CloudWatch, ACM, KMS, CodeBuild, API Gateway, Bedrock, and more) to populate AWS nodes and relationships in
  name: Cartography AWS Intel Module
  slug: aws-ingest
- description: Cartography intel module that calls Google Cloud APIs (Compute, IAM, Cloud SQL, GKE, Cloud Functions, Artifact Registry, Vertex AI) to populate GCP nodes and relationships in the graph.
  name: Cartography Google Cloud Intel Module
  slug: gcp-ingest
- description: Cartography intel module that calls Azure APIs (App Service, AKS, CosmosDB, Container Instance, Key Vault, Storage, Virtual Machines) to populate Azure nodes and relationships in the graph.
  name: Cartography Azure Intel Module
  slug: azure-ingest
- description: Cartography intel module that calls Oracle Cloud Infrastructure APIs (starting with IAM) to populate OCI nodes and relationships.
  name: Cartography Oracle Cloud Intel Module
  slug: oci-ingest
- description: Ingests Okta users, groups, applications, and factors into the graph for identity-focused security analysis.
  name: Cartography Okta Intel Module
  slug: okta-ingest
- description: Ingests Microsoft Entra ID users, groups, applications, and role assignments into the graph.
  name: Cartography Entra ID Intel Module
  slug: entra-id-ingest
- description: Ingests GitHub organizations, repositories, users, and access relationships, enabling code-ownership and secret-exposure graph queries.
  name: Cartography GitHub Intel Module
  slug: github-ingest
- description: Ingests Kubernetes cluster objects (nodes, pods, services, service accounts) for graph-based cluster-security analysis.
  name: Cartography Kubernetes Intel Module
  slug: kubernetes-ingest
- description: Ingests CrowdStrike Falcon hosts and detections, connecting endpoint telemetry to the infrastructure graph.
  name: Cartography CrowdStrike Intel Module
  slug: crowdstrike-ingest
- description: Ingests Cloudflare zones, DNS, and security configurations into the graph for edge-exposure analysis.
  name: Cartography Cloudflare Intel Module
  slug: cloudflare-ingest
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/cartography/plans/cartography-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cartography-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cartography/rate-limits/cartography-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cartography-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cartography/finops/cartography-finops.yml
  title: ''
  type: FinOps
  url: finops/cartography-finops.yml
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/cartography-cncf/cartography/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cartography-cncf/cartography/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cartography-cncf/cartography/blob/master/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://lyft.github.io/cartography/
- group: docs
  title: ''
  type: Documentation
  url: https://lyft.github.io/cartography/
- group: build
  title: Lyft GitHub
  type: GitHubOrg
  url: https://github.com/lyft
- group: other
  title: ''
  type: Repository
  url: https://github.com/lyft/cartography
- group: operate
  title: ''
  type: Issues
  url: https://github.com/lyft/cartography/issues
- group: start
  title: ''
  type: GettingStarted
  url: https://lyft.github.io/cartography/install.html
- group: learn
  title: ''
  type: Tutorial
  url: https://lyft.github.io/cartography/usage/tutorial.html
- group: commercial
  title: Apache 2.0
  type: License
  url: https://github.com/lyft/cartography/blob/master/LICENSE
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/lyft/cartography/releases
- group: operate
  title: Lyft Engineering Blog
  type: Community
  url: https://eng.lyft.com/open-sourcing-cartography-4611ba31a72
created: '2025-01-01'
description: Cartography is an open-source Python security-graph tool originally built at Lyft that consolidates infrastructure assets and the relationships between them into an intuitive Neo4j graph. It ingests data from 30+ cloud, identity, DevOps, and security providers (AWS, GCP, Azure, OCI, Okta, Entra ID, GitHub, Kubernetes, CrowdStrike, and more) and lets security teams answer cross-provider questions such as "which identities can reach which datastores," "which compute instances are exposed to the internet," and "what are the blast radii of a compromised credential."
finops:
- has_sources: false
  method: generated
  name: Cartography Finops
  primary_unit: request
  service_category: API
  slug: cartography-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cartography.png
jsonld:
- class_count: 0
  name: Cartography Context
  property_count: 9
  slug: cartography-context
layout: provider
modified: '2026-04-23'
name: Cartography
nav: Providers
network: true
overview: 'Cartography is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Cloud Security, Graph, CSPM, and Neo4j.


  The Cartography catalog on APIs.io includes 1 JSON-LD context.


  Cartography''s developer surface includes documentation, getting-started guide, tutorials, release notes, and 12 more developer resources.'
plans:
- name: Cartography Plans Pricing
  plan_count: 3
  slug: cartography-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Cartography Rate Limits
  slug: cartography-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 4.7
    discoverability: 62.5
    operational_transparency: 35.7
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cartography/cartography-2026-07-25T204658.png
slug: cartography
tags:
- Security
- Cloud Security
- Graph
- CSPM
- Neo4j
- Open Source
- Lyft
- Asset Inventory
- Identity
website: https://lyft.github.io/cartography/
---
