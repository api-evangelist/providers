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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Standards-based on-device programmability in the PICOS network operating system. RESTCONF (RFC 8040) exposes OPTIONS/HEAD/GET/POST/PATCH/PUT/DELETE over YANG-modelled configuration and state at /restc
  name: PICOS RESTCONF / NETCONF / gNMI Device API
  slug: picos-restconf-netconf-gnmi-device-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Configuration backup snapshots and rollback.
  name: Pica8 Backup API
  slug: pica8-backup-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Global and per-switch (site) configuration generation and comparison.
  name: Pica8 Configuration API
  slug: pica8-configuration-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Configuration files used by the configuration-push function.
  name: Pica8 Configuration File API
  slug: pica8-configurationfile-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Switch groups and their permitted action sets.
  name: Pica8 Group API
  slug: pica8-group-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Ansible playbook execution jobs.
  name: Pica8 Job API
  slug: pica8-job-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Per-switch and per-group license audit and license application.
  name: Pica8 License API
  slug: pica8-license-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Ansible playbook management.
  name: Pica8 Playbook API
  slug: pica8-playbook-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Controller system settings, switch model catalog and user administration.
  name: Pica8 Settings API
  slug: pica8-settings-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: 'Switch inventory and lifecycle: stage, import, DECOM, RMA, logs.'
  name: Pica8 Switch API
  slug: pica8-switch-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: Jinja2 configuration templates and their declared variables.
  name: Pica8 Template API
  slug: pica8-template-api
- baseURL: https://{ampcon-server-ip}/
  baseurl_source: declared
  description: JWT token minting.
  name: Pica8 Token API
  slug: pica8-token-api
artifact_total: 20
common:
- group: auth
  href: https://artifacts.apis.io/pica8/security/pica8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pica8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pica8.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pica8-fs.atlassian.net/wiki
- group: docs
  title: ''
  type: Documentation
  url: https://pica8-fs.atlassian.net/wiki
- group: docs
  title: ''
  type: APIReference
  url: https://pica8-fs.atlassian.net/wiki/spaces/ampcon/pages/753668/AmpCon+API+document
- group: operate
  title: ''
  type: Support
  url: https://www.pica8.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.pica8.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pica8.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pica8
- group: start
  title: ''
  type: Login
  url: https://www.pica8.com/partners/portal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pica8.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pica8.com/support/warranty-and-agreements/
- group: other
  title: ''
  type: Products
  url: https://www.pica8.com/products/
- group: other
  title: ''
  type: Resources
  url: https://www.pica8.com/resources/
- group: operate
  title: ''
  type: Contact
  url: https://www.pica8.com/contact/
- group: docs
  href: https://artifacts.apis.io/pica8/openapi/_original/pica8-ampcon-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/pica8-ampcon-openapi.yml
- group: other
  href: https://artifacts.apis.io/pica8/overlays/pica8-ampcon-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pica8-ampcon-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/pica8/authentication/pica8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pica8-authentication.yml
- group: design
  href: https://artifacts.apis.io/pica8/conventions/pica8-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pica8-conventions.yml
- group: design
  href: https://artifacts.apis.io/pica8/errors/pica8-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pica8-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pica8/data-model/pica8-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pica8-data-model.yml
- group: design
  href: https://artifacts.apis.io/pica8/lifecycle/pica8-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pica8-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pica8/changelog/pica8-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pica8-changelog.yml
- group: design
  href: https://artifacts.apis.io/pica8/conformance/pica8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pica8-conformance.yml
- group: build
  href: https://artifacts.apis.io/pica8/packages/pica8-packages.yml
  title: ''
  type: Packages
  url: packages/pica8-packages.yml
- group: agent
  href: https://artifacts.apis.io/pica8/mcp/pica8-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pica8-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pica8/llms/pica8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pica8-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pica8/plans/pica8-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pica8-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pica8/rate-limits/pica8-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pica8-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/pica8/cli/pica8-cli.yml
  title: ''
  type: CLI
  url: cli/pica8-cli.yml
- group: agent
  href: https://artifacts.apis.io/pica8/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/pica8/terms/pica8-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pica8-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pica8/privacy/pica8-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pica8-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pica8/eligibility/pica8-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pica8-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pica8/data-license/pica8-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pica8-data-license.yml
created: '2026-08-26'
description: 'Pica8 is a Palo Alto, California open-networking software company, first to market with a commercial SDN network operating system in 2012. It publishes PICOS, a Debian-Linux-based network operating system that runs on third-party white-box and brite-box switches (Edgecore, UfiSpace, FS and others), and AmpCon, a centralized controller that automates zero-touch provisioning, configuration templating, image upgrade, licensing and Ansible playbook execution across a fleet of PICOS switches. PICOS exposes standards-based programmatic interfaces on the device itself - RESTCONF over YANG-modelled datastores, NETCONF with get/get-config/get-schema/edit-config, gNMI-over-gRPC streaming telemetry, sFlow v5, OpenFlow 1.3/1.4 and OVSDB in CrossFlow mode - while AmpCon exposes a JWT-authenticated JSON REST API covering templates, global and per-switch configuration, backup and rollback, switch lifecycle (stage/import/DECOM/RMA/upgrade), grouping, licensing, settings and Ansible playbooks
  and jobs. Both are customer-deployed: there is no Pica8-hosted API endpoint, so every base URL is the operator''s own controller or switch address.'
image: https://www.pica8.com/images/pica8-logo.png
layout: provider
modified: '2026-09-16'
name: Pica8
nav: Providers
network: true
overview: 'Pica8 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Backup API, Configuration API, Configuration File API, and 9 more. Tagged areas include Networking, Open Networking, Software Defined Networking, Network Automation, and Network Operating System.


  The Pica8 catalog on APIs.io includes 1 Spectral governance ruleset.


  Pica8''s developer surface includes documentation, API reference, support, engineering blog, authentication, changelog, CLI, and 28 more developer resources.'
plans:
- name: Pica8 Plans Pricing
  plan_count: 0
  slug: pica8-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Pica8 Rate Limits
  slug: pica8-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Pica8 API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: pica8-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 35.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.43
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 15.0
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 39.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/pica8/pica8-2026-09-02T151220.png
security:
- kind: authentication
  name: Pica8 Authentication
  slug: pica8-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Pica8 Domain Security
  slug: pica8-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: pica8-change-and-rollback-config
  slug: pica8-change-and-rollback-config
  url: https://artifacts.apis.io/pica8/skills/pica8-change-and-rollback-config.md
- name: pica8-fleet-audit
  slug: pica8-fleet-audit
  url: https://artifacts.apis.io/pica8/skills/pica8-fleet-audit.md
- name: pica8-onboard-switch
  slug: pica8-onboard-switch
  url: https://artifacts.apis.io/pica8/skills/pica8-onboard-switch.md
slug: pica8
tags:
- Networking
- Open Networking
- Software Defined Networking
- Network Automation
- Network Operating System
- White Box Switching
- Network Management
- Campus Networking
- Data Center Networking
- RESTCONF
- NETCONF
- Telemetry
website: https://www.pica8.com/
---
