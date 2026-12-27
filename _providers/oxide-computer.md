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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Anti-affinity groups give control over instance placement.
  name: Oxide Affinity API
  slug: oxide-computer-affinity-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: API for console authentication
  name: Oxide Console Auth API
  slug: oxide-computer-console-auth-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Information pertaining to the current user.
  name: Oxide Current User API
  slug: oxide-computer-current-user-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Virtual disks are used to store instance-local data which includes the operating system.
  name: Oxide Disks API
  slug: oxide-computer-disks-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Experimental, unstable interfaces, primarily for use by Oxide personnel
  name: Oxide Experimental API
  slug: oxide-computer-experimental-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: External subnets that can be attached to instances.
  name: Oxide External Subnets API
  slug: oxide-computer-external-subnets-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Floating IPs allow a project to allocate well-known IPs to instances.
  name: Oxide Floating Ips API
  slug: oxide-computer-floating-ips-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Images are read-only virtual disks that may be used to boot virtual machines.
  name: Oxide Images API
  slug: oxide-computer-images-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Virtual machine instances are the basic unit of computation. These operations are used for provisioning, controlling, and destroying instances.
  name: Oxide Instances API
  slug: oxide-computer-instances-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: IP pools are collections of external IPs that can be allocated and attached to instances.
  name: Oxide Ip Pools API
  slug: oxide-computer-ip-pools-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Authentication endpoints
  name: Oxide Login API
  slug: oxide-computer-login-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Silo-scoped metrics
  name: Oxide Metrics API
  slug: oxide-computer-metrics-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: System-wide IAM policy
  name: Oxide Policy API
  slug: oxide-computer-policy-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Projects are a grouping of associated resources such as instances and disks within a silo for purposes of billing and access control.
  name: Oxide Projects API
  slug: oxide-computer-projects-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Silos represent a logical partition of users and resources.
  name: Oxide Silos API
  slug: oxide-computer-silos-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Snapshots of virtual disks at a particular point in time.
  name: Oxide Snapshots API
  slug: oxide-computer-snapshots-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Subnet pools are collections of external subnets that can be allocated and attached to instances.
  name: Oxide Subnet Pools API
  slug: oxide-computer-subnet-pools-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Alerts deliver notifications for events that occur on the Oxide rack
  name: Oxide System/alerts API
  slug: oxide-computer-system-alerts-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: These endpoints relate to audit logs.
  name: Oxide System/audit Log API
  slug: oxide-computer-system-audit-log-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: These operations pertain to hardware inventory and management. Racks are the unit of expansion of an Oxide deployment. Racks are in turn composed of sleds, switches, power supplies, and a cabled backp
  name: Oxide System/hardware API
  slug: oxide-computer-system-hardware-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: IP pools are collections of external IPs. Linking a pool to a silo makes it available for allocation by users in that silo.
  name: Oxide System/ip Pools API
  slug: oxide-computer-system-ip-pools-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: 'Metrics provide insight into the operation of the Oxide deployment. These include telemetry on hardware and software components that can be used to understand the current state as well as to diagnose '
  name: Oxide System/metrics API
  slug: oxide-computer-system-metrics-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: This provides rack-level network configuration.
  name: Oxide System/networking API
  slug: oxide-computer-system-networking-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Silos represent a logical partition of users and resources.
  name: Oxide System/silos API
  slug: oxide-computer-system-silos-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Endpoints related to system health
  name: Oxide System/status API
  slug: oxide-computer-system-status-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Subnet pools are collections of external subnets. Linking a pool to a silo makes it available for allocation by users in that silo.
  name: Oxide System/subnet Pools API
  slug: oxide-computer-system-subnet-pools-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Support bundles collect debugging information from the rack for use by Oxide support.
  name: Oxide System/support Bundles API
  slug: oxide-computer-system-support-bundles-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Upload and manage system updates
  name: Oxide System/update API
  slug: oxide-computer-system-update-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: API clients use device access tokens for authentication.
  name: Oxide Tokens API
  slug: oxide-computer-tokens-api
- baseURL: https://{oxide-control-plane-host}
  baseurl_source: declared
  description: Virtual Private Clouds (VPCs) provide isolated network environments for managing and deploying services.
  name: Oxide Vpcs API
  slug: oxide-computer-vpcs-api
artifact_total: 42
asyncapis:
- description: ''
  name: Oxide Computer Alerts Webhooks
  slug: oxide-computer-alerts-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://oxide.computer/blog/feed/
- group: other
  href: https://artifacts.apis.io/oxide-computer/capabilities/oxide-computer-capability-edges.yml
  title: Oxide Business Capability Map
  type: CapabilityMap
  url: capabilities/oxide-computer-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/oxide-computer/overlays/oxide-computer-region-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oxide-computer-region-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://oxide.computer
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.oxide.computer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oxide.computer
- group: docs
  title: ''
  type: APIReference
  url: https://docs.oxide.computer/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.oxide.computer/guides/quickstart
- group: company
  title: ''
  type: Blog
  url: https://oxide.computer/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oxidecomputer
- group: operate
  title: ''
  type: Support
  url: https://oxide.computer/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oxide.computer/privacy-policy
- group: operate
  href: https://artifacts.apis.io/oxide-computer/changelog/oxide-computer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oxide-computer-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.oxide.computer/release-notes/system
- group: design
  href: https://artifacts.apis.io/oxide-computer/lifecycle/oxide-computer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oxide-computer-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/oxide-computer/packages/oxide-computer-packages.yml
  title: ''
  type: Packages
  url: packages/oxide-computer-packages.yml
- group: build
  href: https://artifacts.apis.io/oxide-computer/packages/oxide-computer-packages.yml
  title: ''
  type: SDKs
  url: packages/oxide-computer-packages.yml
- group: build
  href: https://artifacts.apis.io/oxide-computer/cli/oxide-computer-cli.yml
  title: ''
  type: CLI
  url: cli/oxide-computer-cli.yml
- group: agent
  href: https://artifacts.apis.io/oxide-computer/llms/oxide-computer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxide-computer-llms.txt
- group: agent
  href: https://artifacts.apis.io/oxide-computer/well-known/oxide-computer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oxide-computer-well-known.yml
- group: auth
  href: https://artifacts.apis.io/oxide-computer/well-known/oxide-computer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oxide-computer-security.txt
- group: auth
  href: https://artifacts.apis.io/oxide-computer/security/oxide-computer-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oxide-computer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oxide-computer/security/oxide-computer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oxide-computer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oxide-computer/security/oxide-computer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxide-computer-domain-security.yml
- group: design
  href: https://artifacts.apis.io/oxide-computer/conformance/oxide-computer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oxide-computer-conformance.yml
- group: design
  href: https://artifacts.apis.io/oxide-computer/conventions/oxide-computer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oxide-computer-conventions.yml
- group: design
  href: https://artifacts.apis.io/oxide-computer/data-model/oxide-computer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oxide-computer-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/oxide-computer/plans/oxide-computer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oxide-computer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oxide-computer/rate-limits/oxide-computer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oxide-computer-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/oxide-computer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oxide-computer/asyncapi/oxide-computer-alerts-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oxide-computer-alerts-webhooks.yml
- group: other
  href: https://artifacts.apis.io/oxide-computer/privacy/oxide-computer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oxide-computer-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oxidecomputer/claude-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oxidecomputer/attend
created: '2026-08-26'
description: 'Oxide Computer Company builds a rack-scale cloud computer: integrated server sleds (Gimlet), a rack-level switch (Sidecar), Oxide''s own illumos distribution (Helios), the Propolis/bhyve hypervisor and the Crucible distributed block store, all driven by a single control plane called Nexus. Nexus exposes the Oxide Region API, a 315-operation OpenAPI 3.0.3 REST contract covering silos, projects, instances, disks, snapshots, images, VPCs, subnets, firewall rules, floating and ephemeral IPs, IP pools, affinity groups, alerts and webhook receivers, audit log, metrics/OxQL, hardware inventory, BGP/BFD networking, SAML and SCIM identity, support bundles and system update. Because the product is a rack a customer owns, the API is served from the customer''s own control-plane domain rather than a vendor-hosted endpoint. Oxide publishes first-party Rust, TypeScript and Go SDKs, an `oxide` CLI, a Terraform provider and a Packer plugin, and develops essentially the entire stack in the
  open on GitHub.'
finops:
- has_sources: true
  method: derived
  name: Oxide Finops
  primary_unit: ''
  service_category: ''
  slug: oxide-computer-finops
  template: true
image: https://oxide.computer/favicon.png
layout: provider
modified: '2026-10-06'
name: Oxide
nav: Providers
network: true
overview: 'Oxide publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Affinity API, Console Auth API, Current User API, and 27 more. Tagged areas include Cloud Computing, Infrastructure, Compute, Virtualization, and Networking.


  The Oxide catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Oxide''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, release notes, and 27 more developer resources.'
plans:
- name: Oxide Plans Pricing
  plan_count: 0
  slug: oxide-computer-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Oxide Rate Limits
  slug: oxide-computer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Oxide API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 12
  slug: oxide-computer-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 43.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.8
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 47.8
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 45.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/oxide-computer/oxide-computer-2026-09-02T150902.png
security:
- kind: authentication
  name: Oxide Authentication
  slug: oxide-computer-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Oxide Domain Security
  slug: oxide-computer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oxide Vulnerability Disclosure
  slug: oxide-computer-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: oxide-configure-networking
  slug: oxide-computer-configure-networking
  url: https://artifacts.apis.io/oxide-computer/skills/oxide-computer-configure-networking.md
- name: oxide-manage-storage
  slug: oxide-computer-manage-storage
  url: https://artifacts.apis.io/oxide-computer/skills/oxide-computer-manage-storage.md
- name: oxide-provision-instance
  slug: oxide-computer-provision-instance
  url: https://artifacts.apis.io/oxide-computer/skills/oxide-computer-provision-instance.md
- name: oxide-receive-alerts
  slug: oxide-computer-receive-alerts
  url: https://artifacts.apis.io/oxide-computer/skills/oxide-computer-receive-alerts.md
slug: oxide-computer
tags:
- Cloud Computing
- Infrastructure
- Compute
- Virtualization
- Networking
- Storage
- Hardware
- On-Premises
- Private Cloud
- Open Source
website: https://oxide.computer
---
