---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Fluidstack Agentic Access
  operation_count: 14
  slug: fluidstack-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.atlas.fluidstack.io/api/v1alpha1
  baseurl_source: declared
  description: The Clusters API from Fluidstack — 1 operation(s) for clusters.
  name: Fluidstack Clusters API
  slug: fluidstack-clusters-api
- baseURL: https://api.atlas.fluidstack.io/api/v1alpha1
  baseurl_source: declared
  description: The Instances API from Fluidstack — 2 operation(s) for instances.
  name: Fluidstack Instances API
  slug: fluidstack-instances-api
- baseURL: https://api.atlas.fluidstack.io/api/v1alpha1
  baseurl_source: declared
  description: The Invitations API from Fluidstack — 2 operation(s) for invitations.
  name: Fluidstack Invitations API
  slug: fluidstack-invitations-api
- baseURL: https://api.atlas.fluidstack.io/api/v1alpha1
  baseurl_source: declared
  description: The Members API from Fluidstack — 2 operation(s) for members.
  name: Fluidstack Members API
  slug: fluidstack-members-api
- baseURL: https://api.atlas.fluidstack.io/api/v1alpha1
  baseurl_source: declared
  description: The Organizations API from Fluidstack — 1 operation(s) for organizations.
  name: Fluidstack Organizations API
  slug: fluidstack-organizations-api
- baseURL: https://api.atlas.fluidstack.io/api/v1alpha1
  baseurl_source: declared
  description: The Regions API from Fluidstack — 1 operation(s) for regions.
  name: Fluidstack Regions API
  slug: fluidstack-regions-api
- baseURL: https://api.atlas.fluidstack.io/api/v1alpha1
  baseurl_source: declared
  description: The User API from Fluidstack — 2 operation(s) for user.
  name: Fluidstack User API
  slug: fluidstack-user-api
artifact_total: 42
collections:
- collection_type: open
  name: Management Clusters API
  slug: open-fluidstack-clusters-api
- collection_type: open
  name: Management Clusters Instances API
  slug: open-fluidstack-instances-api
- collection_type: open
  name: Management Clusters Invitations API
  slug: open-fluidstack-invitations-api
- collection_type: open
  name: Management API
  slug: open-fluidstack-management-api
- collection_type: open
  name: Management Clusters Members API
  slug: open-fluidstack-members-api
- collection_type: open
  name: Management Clusters Organizations API
  slug: open-fluidstack-organizations-api
- collection_type: open
  name: Management Clusters Regions API
  slug: open-fluidstack-regions-api
- collection_type: open
  name: Management Clusters User API
  slug: open-fluidstack-user-api
common:
- group: design
  href: https://artifacts.apis.io/fluidstack/rules/fluidstack-rules.yml
  title: ''
  type: Spectral
  url: rules/fluidstack-rules.yml
- group: design
  href: https://artifacts.apis.io/fluidstack/json-ld/fluidstack-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluidstack-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluidstack/vocabulary/fluidstack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluidstack-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fluidstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fluidstack/data-model/fluidstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluidstack-data-model.yml
- group: design
  href: https://artifacts.apis.io/fluidstack/errors/fluidstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluidstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fluidstack/conformance/fluidstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluidstack-conformance.yml
- group: other
  href: https://artifacts.apis.io/fluidstack/hosts/fluidstack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluidstack-hosts.yml
- group: build
  href: https://artifacts.apis.io/fluidstack/integrations/fluidstack-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fluidstack-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fluidstack/vendors/fluidstack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluidstack-vendors.yml
- group: build
  href: https://artifacts.apis.io/fluidstack/packages/fluidstack-packages.yml
  title: ''
  type: Packages
  url: packages/fluidstack-packages.yml
- group: other
  href: https://artifacts.apis.io/fluidstack/capabilities/fluidstack-capability-edges.yml
  title: Fluidstack Business Capability Map
  type: CapabilityMap
  url: capabilities/fluidstack-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fluidstack/agentic-access/fluidstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluidstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fluidstack/security/fluidstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluidstack-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fluidstack/authentication/fluidstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluidstack-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.fluidstack.io
- group: start
  title: ''
  type: Portal
  url: https://docs.fluidstack.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluidstack.io/getting-started/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fluidstack.io/getting-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluidstack.io/projects/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluidstack.io/kubernetes/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluidstack.io/slurm/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluidstack.io/lighthouse/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fluidstack.io/api-reference/management-api
- group: build
  title: fluidctl CLI
  type: SDKs
  url: https://docs.fluidstack.io/cli-reference/fluidctl
- group: company
  title: ''
  type: About
  url: https://www.fluidstack.io/about-us/about
- group: company
  title: ''
  type: Blog
  url: https://www.fluidstack.io/about-us/blog
- group: company
  title: ''
  type: Careers
  url: https://www.fluidstack.io/about-us/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.fluidstack.io/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fluidstack
created: '2026-05-25'
description: Fluidstack is an AI cloud platform that builds and operates high-performance, single-tenant GPU clusters for top AI labs, governments, and enterprises. Founded in 2017 out of Oxford University and now headquartered in New York City, Fluidstack manages more than 100,000 GPUs across its global network and has been selected by customers including Anthropic, Meta, Mistral, Poolside, Black Forest Labs, and Character.AI. Its core offering combines on-demand bare-metal GPU clusters (including thousands of NVIDIA H200s with InfiniBand) with managed Kubernetes and managed Slurm orchestration layers, Lighthouse observability, and human-on-call site reliability. Fluidstack exposes a global REST Management API (api.atlas.fluidstack.io/api/v1alpha1) and the fluidctl CLI for managing organizations, projects, regions, clusters, instances, members, invitations, and SSH keys. The platform is GDPR, SOC 2 Type 2, and ISO 27001 certified, and was awarded ClusterMAX Gold by SemiAnalysis.
features:
- On-demand single-tenant GPU clusters with isolated hardware, network, and storage
- Immediate access to thousands of NVIDIA H200 GPUs with InfiniBand interconnect
- Managed Kubernetes — bare-metal container orchestration with NVIDIA operators and health checks
- Managed Slurm — bare-metal batch orchestration with user management and topology-aware scheduling
- Lighthouse observability and monitoring for GPU clusters
- Global Management API (v1alpha1) at api.atlas.fluidstack.io for clusters, instances, regions, members, invitations, and SSH keys
- fluidctl command-line tool with auth, capacity, instance-types, instances, kubernetes, projects, slurm commands
- Bearer token authentication with optional X-PROJECT-ID header scoping
- Custom data centers — selected by Anthropic to deliver capacity in New York and Texas
- Demonstrated rapid deployment — 2,500+ GPUs delivered to Poolside in 48 hours
- 100,000+ GPUs under management across the network
- 15-minute response SLA with direct engineer maintenance and audit logs
- GDPR, SOC 2 Type 2, and ISO 27001 certified
- ClusterMAX Gold awarded by SemiAnalysis (Nov 2025)
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fluidstack.png
json_schemas:
- name: Cluster
  property_count: 7
  slug: fluidstack-cluster
- name: Instance
  property_count: 13
  slug: fluidstack-instance
- name: Invitation
  property_count: 3
  slug: fluidstack-invitation
- name: OrganizationMember
  property_count: 4
  slug: fluidstack-organization-member
- name: Organization
  property_count: 3
  slug: fluidstack-organization
- name: Region
  property_count: 2
  slug: fluidstack-region
- name: SSHKey
  property_count: 2
  slug: fluidstack-sshkey
jsonld:
- class_count: 12
  name: Fluidstack Context
  property_count: 19
  slug: fluidstack-context
layout: provider
modified: '2026-05-25'
name: Fluidstack
nav: Providers
network: true
overview: 'Fluidstack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Clusters API, Instances API, Invitations API, and 4 more. Tagged areas include Artificial Intelligence, GPU, Cloud, Compute, and Infrastructure.


  The Fluidstack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fluidstack''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, and 25 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Fluidstack API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: fluidstack-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 17.9
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.82
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fluidstack/fluidstack-2026-06-20T181337.png
security:
- kind: authentication
  name: Fluidstack Authentication
  slug: fluidstack-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fluidstack Domain Security
  slug: fluidstack-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: fluidstack-manage-user-keys
  slug: fluidstack-manage-user-keys
  url: https://artifacts.apis.io/fluidstack/skills/fluidstack-manage-user-keys.md
slug: fluidstack
tags:
- Artificial Intelligence
- GPU
- Cloud
- Compute
- Infrastructure
- Machine Learning
- Foundation Models
- Training
- Inference
- Kubernetes
- Slurm
- Bare Metal
- NVIDIA
- Infini Band
- Data Center
- Model Training
website: https://www.fluidstack.io
---
