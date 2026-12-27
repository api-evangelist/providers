---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: On-appliance REST API exposed by every SC//HyperCore (HC3) clustered node for automating virtual machines, virtual disks, networks, snapshots, snapshot schedules, replication, node and cluster operati
  name: SC//HyperCore REST API
  slug: schypercore-rest-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: Manage Fleet Manager API access independently of users
  name: Scale Computing API Keys API
  slug: scale-computing-api-keys-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Clusters API from Scale Computing — 10 operation(s) for clusters.
  name: Scale Computing Clusters API
  slug: scale-computing-clusters-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: Issues reported by SC//HyperCore clusters
  name: Scale Computing Conditions API
  slug: scale-computing-conditions-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Health API from Scale Computing — 1 operation(s) for health.
  name: Scale Computing Health API
  slug: scale-computing-health-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: Historical tracking of CPU, RAM and Storage metrics across your fleet
  name: Scale Computing Metrics API
  slug: scale-computing-metrics-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Nodes API from Scale Computing — 5 operation(s) for nodes.
  name: Scale Computing Nodes API
  slug: scale-computing-nodes-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: Audit log of many user and system-generated events in Fleet Manager
  name: Scale Computing Organization Activities API
  slug: scale-computing-organization-activities-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Organization API from Scale Computing — 2 operation(s) for organization.
  name: Scale Computing Organization API
  slug: scale-computing-organization-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Organization Salesforce Account API from Scale Computing — 1 operation(s) for organization salesforce account.
  name: Scale Computing Organization Salesforce Account API
  slug: scale-computing-organization-salesforce-account-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Organizations API from Scale Computing — 4 operation(s) for organizations.
  name: Scale Computing Organizations API
  slug: scale-computing-organizations-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The OrganizationUser API from Scale Computing — 1 operation(s) for organizationuser.
  name: Scale Computing Organization User API
  slug: scale-computing-organizationuser-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Salesforce API from Scale Computing — 1 operation(s) for salesforce.
  name: Scale Computing Salesforce API
  slug: scale-computing-salesforce-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Staged Clusters API from Scale Computing — 4 operation(s) for staged clusters.
  name: Scale Computing Staged Clusters API
  slug: scale-computing-staged-clusters-api
- baseURL: https://api.scalecomputing.com
  baseurl_source: declared
  description: The Users API from Scale Computing — 13 operation(s) for users.
  name: Scale Computing Users API
  slug: scale-computing-users-api
- baseURL: https://{clustered_node_ip}/rest/v1
  baseurl_source: declared
  description: Virtual Machines on SC//HyperCore clusters
  name: Scale Computing Vms API
  slug: scale-computing-vms-api
- baseURL: https://{clustered_node_ip}/rest/v1
  baseurl_source: declared
  description: The Organization Roles API from Scale Computing — 2 operation(s) for organization roles.
  name: Scale Computing Organization Roles API
  slug: scale-computing-organization-roles-api
- baseURL: https://{clustered_node_ip}/rest/v1
  baseurl_source: declared
  description: The Organization Users API from Scale Computing — 1 operation(s) for organization users.
  name: Scale Computing Organization Users API
  slug: scale-computing-organization-users-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/scale-computing/capabilities/scale-computing-capability-edges.yml
  title: Scale Computing Business Capability Map
  type: CapabilityMap
  url: capabilities/scale-computing-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/scale-computing/overlays/scale-computing-fleet-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scale-computing-fleet-manager-overlay.yaml
- group: other
  href: https://artifacts.apis.io/scale-computing/overlays/scale-computing-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scale-computing-core-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/scale-computing/security/scale-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scale-computing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scalecomputing.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.scalecomputing.com/api/v2
- group: docs
  title: ''
  type: APIReference
  url: https://api.scalecomputing.com/api/v2
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/ScaleComputing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ScaleComputing
- group: operate
  title: ''
  type: Support
  url: https://www.scalecomputing.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.scalecomputing.com/
- group: company
  title: ''
  type: Blog
  url: https://www.scalecomputing.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scalecomputing.com/pricing
- group: start
  title: ''
  type: Login
  url: https://fleet.scalecomputing.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scalecomputing.com/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scalecomputing.com/privacy-policy
- group: docs
  href: https://artifacts.apis.io/scale-computing/json-schema/scale-computing-fleet-manager-application-manifest.json
  title: ''
  type: JSONSchema
  url: json-schema/scale-computing-fleet-manager-application-manifest.json
- group: build
  href: https://artifacts.apis.io/scale-computing/packages/scale-computing-packages.yml
  title: ''
  type: Packages
  url: packages/scale-computing-packages.yml
- group: build
  href: https://artifacts.apis.io/scale-computing/packages/scale-computing-packages.yml
  title: ''
  type: SDKs
  url: packages/scale-computing-packages.yml
- group: auth
  href: https://artifacts.apis.io/scale-computing/authentication/scale-computing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scale-computing-authentication.yml
- group: design
  href: https://artifacts.apis.io/scale-computing/conventions/scale-computing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scale-computing-conventions.yml
- group: design
  href: https://artifacts.apis.io/scale-computing/errors/scale-computing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scale-computing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scale-computing/data-model/scale-computing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scale-computing-data-model.yml
- group: design
  href: https://artifacts.apis.io/scale-computing/conformance/scale-computing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scale-computing-conformance.yml
- group: design
  href: https://artifacts.apis.io/scale-computing/lifecycle/scale-computing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scale-computing-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/scale-computing/rate-limits/scale-computing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scale-computing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scale-computing/plans/scale-computing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scale-computing-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/scale-computing/llms/scale-computing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scale-computing-llms.txt
- group: agent
  href: https://artifacts.apis.io/scale-computing/mcp/scale-computing-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/scale-computing-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scale-computing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/scale-computing/well-known/scale-computing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scale-computing-well-known.yml
- group: other
  href: https://artifacts.apis.io/scale-computing/privacy/scale-computing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scale-computing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scale-computing/compliance/scale-computing-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scale-computing-compliance.yml
created: '2026-08-26'
description: 'Scale Computing builds SC//Platform, an edge-computing and hyperconverged infrastructure stack made up of SC//HyperCore (a self-healing KVM-based virtualization and storage OS that runs on clustered appliance nodes) and SC//Fleet Manager (a cloud console that monitors, updates and orchestrates thousands of distributed HyperCore clusters, VMs and containerized edge applications from one place). The programmable surface is split the same way: SC//HyperCore exposes an on-appliance REST API at /rest/v1 on each clustered node for VM, disk, network, snapshot and replication automation, while SC//Fleet Manager exposes a public, API-key-authenticated cloud REST API at api.scalecomputing.com for fleet-wide clusters, virtual machines, conditions, metrics, organization activity and API-key management. Scale Computing also ships and maintains a first-party Ansible collection and Terraform provider for HyperCore, publishes REST API example scripts on GitHub, and defines a JSON Schema for
  Fleet Manager application manifests used by its edge application lifecycle management feature.'
image: https://www.scalecomputing.com/asset-transforms/_1200x630_letterbox_center-center_82_none/scale-computing-logo.png?mtime=1778613063
json_schemas:
- name: Fleet Manager Application Manifest
  property_count: 4
  slug: scale-computing-fleet-manager-application-manifest
layout: provider
modified: '2026-08-26'
name: Scale Computing
nav: Providers
network: true
overview: 'Scale Computing publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including API Keys API, Clusters API, Conditions API, and 15 more. Tagged areas include Edge Computing, Hyperconverged Infrastructure, Virtualization, Infrastructure Management, and Fleet Management.


  The Scale Computing catalog on APIs.io includes 1 Spectral governance ruleset.


  Scale Computing''s developer surface includes documentation, API reference, support, engineering blog, pricing, authentication, and 27 more developer resources.'
plans:
- name: Scale Computing Plans Pricing
  plan_count: 0
  slug: scale-computing-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Scale Computing Rate Limits
  slug: scale-computing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Scale Computing API Rules
  rule_count: 50
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 9
  slug: scale-computing-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.48
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 45.5
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 40.5
  provenance:
    conformance: derived
    contracts:
      callable: 41.2
      derived: 0
      marker_coverage: 58.8
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scale-computing/scale-computing-2026-09-02T154508.png
security:
- kind: authentication
  name: Scale Computing Authentication
  slug: scale-computing-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Scale Computing Domain Security
  slug: scale-computing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scale Computing Vulnerability Disclosure
  slug: scale-computing-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Scale Computing Trust Center
  slug: scale-computing-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: scale-computing-api-key-lifecycle
  slug: scale-computing-api-key-lifecycle
  url: https://artifacts.apis.io/scale-computing/skills/scale-computing-api-key-lifecycle.md
- name: scale-computing-cluster-tagging
  slug: scale-computing-cluster-tagging
  url: https://artifacts.apis.io/scale-computing/skills/scale-computing-cluster-tagging.md
- name: scale-computing-fleet-health-triage
  slug: scale-computing-fleet-health-triage
  url: https://artifacts.apis.io/scale-computing/skills/scale-computing-fleet-health-triage.md
- name: scale-computing-fleet-metrics
  slug: scale-computing-fleet-metrics
  url: https://artifacts.apis.io/scale-computing/skills/scale-computing-fleet-metrics.md
slug: scale-computing
tags:
- Edge Computing
- Hyperconverged Infrastructure
- Virtualization
- Infrastructure Management
- Fleet Management
- Virtual Machines
- Observability
- Infrastructure as Code
- Kubernetes
website: https://www.scalecomputing.com/
---
