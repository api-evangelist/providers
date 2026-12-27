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
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Tintri REST API (version v310.91, mapping to TXOS 4.5 and Tintri Global Center 4.1+) runs on each VMstore appliance and TGC instance. It is session-authenticated (POST /api/v310/session/login with
  name: Tintri VMstore REST API
  slug: tintri-vmstore-rest-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://tintri.com/feed/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Tintri/tintri-rest-api/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Tintri/tintri-rest-api/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/tintri/security/tintri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tintri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tintri.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tintri.github.io/tintri-rest-api/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://tintri.github.io/tintri-rest-api/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://tintri.github.io/tintri-rest-api/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tintri
- group: company
  title: ''
  type: Blog
  url: https://tintri.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://tintri.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tintri.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tintri.com/terms-of-use/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/Tintri/tintri-rest-api
- group: build
  href: https://artifacts.apis.io/tintri/packages/tintri-packages.yml
  title: ''
  type: Packages
  url: packages/tintri-packages.yml
- group: build
  href: https://artifacts.apis.io/tintri/packages/tintri-packages.yml
  title: ''
  type: SDKs
  url: packages/tintri-packages.yml
- group: auth
  href: https://artifacts.apis.io/tintri/authentication/tintri-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tintri-authentication.yml
- group: design
  href: https://artifacts.apis.io/tintri/conventions/tintri-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tintri-conventions.yml
- group: design
  href: https://artifacts.apis.io/tintri/lifecycle/tintri-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tintri-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tintri/data-model/tintri-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tintri-data-model.yml
- group: design
  href: https://artifacts.apis.io/tintri/conformance/tintri-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tintri-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tintri/well-known/tintri-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tintri-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tintri/mcp/tintri-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tintri-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tintri/llms/tintri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tintri-llms.txt
- group: agent
  href: https://artifacts.apis.io/tintri/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/tintri/terms/tintri-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tintri-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tintri/privacy/tintri-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tintri-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tintri/eligibility/tintri-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tintri-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tintri/data-license/tintri-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tintri-data-license.yml
created: '2026-07-17'
description: 'Tintri, now part of DDN, builds intelligent enterprise data-management and storage infrastructure: the VMstore virtualization-aware storage platform, the Tintri Cloud Platform (TCP) and Cloud Engine (TCE), and the Tintri Global Center (TGC) management fabric. Tintri exposes a versioned, session-authenticated REST API (v310) on every VMstore appliance and TGC instance, letting operators automate VM- and virtual-disk-level provisioning, snapshots, replication, QoS, alerting, and per-VM analytics. First-party automation ships as a Python SDK (PySDK), a PowerShell Automation Toolkit, Ansible playbooks, and Kubernetes CSI and OpenStack Cinder storage drivers, all published in the public Tintri GitHub organization alongside the REST API reference and code examples.'
image: https://tintri.github.io/tintri-rest-api/TintriLogo-300.png
layout: provider
modified: '2026-10-06'
name: Tintri
nav: Providers
network: true
overview: 'Tintri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Data Management, Infrastructure, and Virtualization.


  Tintri''s developer surface includes documentation, API reference, engineering blog, support, getting-started guide, authentication, and 23 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: base
      contribution: -2.64
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 26.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.49
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 24.5
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tintri/tintri-2026-09-02T163809.png
security:
- kind: authentication
  name: Tintri Authentication
  slug: tintri-authentication
  summary_line: session · 1 scheme
- kind: domain-security
  name: Tintri Domain Security
  slug: tintri-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Monitor Tintri VMstore alerts and VM performance
  slug: tintri-monitor-alerts
  url: https://artifacts.apis.io/tintri/skills/tintri-monitor-alerts.md
- name: Snapshot a VM on Tintri VMstore
  slug: tintri-snapshot-vm
  url: https://artifacts.apis.io/tintri/skills/tintri-snapshot-vm.md
slug: tintri
tags:
- Company
- Storage
- Data Management
- Infrastructure
- Virtualization
- Cloud
- Kubernetes
- DevOps
- Enterprise
- REST API
website: https://tintri.com/
---
