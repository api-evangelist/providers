---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 5
  name: CUDO Compute Agentic Access
  operation_count: 122
  slug: cudo-compute-agentic-access
  summary_line: 122 operations · 66 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: The Billing API from CUDO Compute — 4 operation(s) for billing.
  name: CUDO Compute Billing API
  slug: cudo-compute-billing-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: The Disks API from CUDO Compute — 5 operation(s) for disks.
  name: CUDO Compute Disks API
  slug: cudo-compute-disks-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: The Images API from CUDO Compute — 3 operation(s) for images.
  name: CUDO Compute Images API
  slug: cudo-compute-images-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: The Networks API from CUDO Compute — 5 operation(s) for networks.
  name: CUDO Compute Networks API
  slug: cudo-compute-networks-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: The SSH Keys API from CUDO Compute — 3 operation(s) for ssh keys.
  name: CUDO Compute SSH Keys API
  slug: cudo-compute-ssh-keys-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  conformant_ops: 2
  description: The Virtual Machines API from CUDO Compute — 10 operation(s) for virtual machines.
  name: CUDO Compute Virtual Machines API
  slug: cudo-compute-virtual-machines-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: API keys allow you to authenticate requests with the CUDO Compute API.
  name: CUDO Compute API keys API
  slug: cudo-compute-api-keys-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  conformant_ops: 0
  description: 'Clusters are high-performance computing environments that can be used to run large-scale parallel and distributed applications. Related guide: [Clusters](https://www.cudocompute.com/docs/clusters)'
  name: CUDO Compute Clusters API
  slug: cudo-compute-clusters-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  conformant_ops: 1
  description: 'Bare-metal machines are dedicated physical servers for high-performance computing, offering full control and isolation from other users. Related guide: [Bare metal](https://www.cudocompute.com/docs/ba'
  name: CUDO Compute Machines API
  slug: cudo-compute-machines-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: 'Store large amounts of unstructured data, including audio, video and user uploaded files. Related guide: [Object storage](https://www.cudocompute.com/docs/object-storage)'
  name: CUDO Compute Object storage API
  slug: cudo-compute-object-storage-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: Projects are containers for cloud resources, such as virtual machines & clusters.
  name: CUDO Compute Projects API
  slug: cudo-compute-projects-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: Operations for searching available compute resources.
  name: CUDO Compute Resources API
  slug: cudo-compute-resources-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: Operations related to user accounts and identity verification.
  name: CUDO Compute Users API
  slug: cudo-compute-users-api
- baseURL: https://rest.compute.cudo.org
  baseurl_source: declared
  description: 'Volumes are high-performance Network File Systems that allow cluster machines to share training data and model checkpoints. Related guide: [Volumes](https://www.cudocompute.com/docs/volumes)'
  name: CUDO Compute Volumes API
  slug: cudo-compute-volumes-api
artifact_total: 30
collections:
- collection_type: open
  name: CUDO Compute Billing API
  slug: open-cudo-compute-billing-api
- collection_type: open
  name: CUDO Compute Billing Data Centers API
  slug: open-cudo-compute-data-centers-api
- collection_type: open
  name: CUDO Compute Billing Disks API
  slug: open-cudo-compute-disks-api
- collection_type: open
  name: CUDO Compute Billing Images API
  slug: open-cudo-compute-images-api
- collection_type: open
  name: CUDO Compute Billing Machine Types API
  slug: open-cudo-compute-machine-types-api
- collection_type: open
  name: CUDO Compute Billing Networks API
  slug: open-cudo-compute-networks-api
- collection_type: open
  name: CUDO Compute Billing SSH Keys API
  slug: open-cudo-compute-ssh-keys-api
- collection_type: open
  name: CUDO Compute Billing Virtual Machines API
  slug: open-cudo-compute-virtual-machines-api
- collection_type: open
  name: CUDO Compute API
  slug: open-cudo-compute
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cudocompute.com/blog
- group: other
  href: https://artifacts.apis.io/cudo-compute/capabilities/cudo-compute-capability-edges.yml
  title: CUDO Compute Business Capability Map
  type: CapabilityMap
  url: capabilities/cudo-compute-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cudo-compute/agentic-access/cudo-compute-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cudo-compute-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cudo-compute/security/cudo-compute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cudo-compute-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cudo-compute/authentication/cudo-compute-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cudo-compute-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CudoVentures
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cudo-ventures
- group: company
  title: ''
  type: Website
  url: https://www.cudocompute.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cudocompute.com/docs/api
- group: commercial
  href: https://artifacts.apis.io/cudo-compute/plans/cudo-compute-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cudo-compute-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cudo-compute/rate-limits/cudo-compute-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cudo-compute-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cudo-compute/finops/cudo-compute-finops.yml
  title: ''
  type: FinOps
  url: finops/cudo-compute-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cudocompute.com/feed/
created: '2026-06-21'
description: CUDO Compute is a global GPU and cloud compute platform and marketplace that provisions on-demand and reserved virtual machines, bare metal, and multi-node GPU clusters across a distributed network of data centers. Its versioned, resource-oriented REST API (with a parallel gRPC surface) lets developers create and manage virtual machines, machine types, data centers, disks, networks, images, SSH keys, object storage, and billing programmatically.
finops:
- has_sources: true
  method: generated
  name: CUDO Compute Finops
  primary_unit: ''
  service_category: Compute
  slug: cudo-compute-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cudo-compute.png
layout: provider
modified: '2026-10-06'
name: CUDO Compute
nav: Providers
network: true
overview: 'CUDO Compute publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Billing API, Disks API, Images API, and 11 more. Tagged areas include GPU, Cloud Compute, Infrastructure, Virtual Machines, and Marketplace.


  The CUDO Compute catalog on APIs.io includes 1 Spectral governance ruleset.


  CUDO Compute''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: CUDO Compute Plans Pricing
  plan_count: 3
  slug: cudo-compute-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: CUDO Compute Rate Limits
  slug: cudo-compute-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: CUDO Compute API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 6
  slug: cudo-compute-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 67.8
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cudo-compute/cudo-compute-2026-07-25T210908.png
security:
- kind: authentication
  name: CUDO Compute Authentication
  slug: cudo-compute-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CUDO Compute Domain Security
  slug: cudo-compute-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cudo-compute
tags:
- GPU
- Cloud Compute
- Infrastructure
- Virtual Machines
- Marketplace
website: https://www.cudocompute.com
---
