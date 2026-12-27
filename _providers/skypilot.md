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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skypilot.ai/en/latest/reference/tpu.html
- group: operate
  href: https://artifacts.apis.io/skypilot/changelog/skypilot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skypilot-changelog.yml
- group: auth
  href: https://artifacts.apis.io/skypilot/authentication/skypilot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skypilot-authentication.yml
- group: agent
  href: https://artifacts.apis.io/skypilot/llms/skypilot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skypilot-llms.txt
- group: other
  href: https://artifacts.apis.io/skypilot/hosts/skypilot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skypilot-hosts.yml
- group: other
  href: https://artifacts.apis.io/skypilot/vendors/skypilot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skypilot-vendors.yml
- group: build
  href: https://artifacts.apis.io/skypilot/packages/skypilot-packages.yml
  title: ''
  type: SDKs
  url: packages/skypilot-packages.yml
- group: build
  href: https://artifacts.apis.io/skypilot/packages/skypilot-packages.yml
  title: ''
  type: Packages
  url: packages/skypilot-packages.yml
- group: auth
  href: https://artifacts.apis.io/skypilot/security/skypilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skypilot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.skypilot.co/en/latest/docs/index.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skypilot.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skypilot.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skypilot.ai/en/latest/getting-started/quickstart.html
- group: company
  title: ''
  type: Blog
  url: https://skypilot.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skypilot-org
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skypilot.ai/privacy-policy
- group: other
  href: https://artifacts.apis.io/skypilot/privacy/skypilot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skypilot-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skypilot-org/skypilot
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://docs.skypilot.co/en/latest/docs/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: SkyPilot is an open-source AI compute orchestration platform that enables developers to run large‑scale machine‑learning workloads across multiple clouds, on‑premise clusters, and HPC schedulers. It provides a unified interface for launching, managing, and scaling jobs on Kubernetes, Slurm, and over 20 cloud providers, supporting popular frameworks such as PyTorch, TensorFlow, and DeepSpeed. The project is backed by a vibrant community and recent $20M seed funding, aiming to simplify AI infrastructure for enterprises and researchers alike.
layout: provider
modified: '2026-10-22'
name: SkyPilot
nav: Providers
network: true
overview: 'SkyPilot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Open Source, Compute, and Orchestration.


  SkyPilot''s developer surface includes API reference, changelog, authentication, documentation, getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 64.4
    discoverability: 51.8
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skypilot/skypilot-2026-11-03T143319.png
security:
- kind: authentication
  name: SkyPilot Authentication
  slug: skypilot-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SkyPilot Domain Security
  slug: skypilot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skypilot
tags:
- Company
- Artificial Intelligence
- Open Source
- Compute
- Orchestration
website: https://docs.skypilot.co/en/latest/docs/index.html
---
