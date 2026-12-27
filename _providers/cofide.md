---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://get.cofide.dev
  baseurl_source: declared
  description: Cofide API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Cofide API
  slug: cofide-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/cofide/rules/cofide-rules.yml
  title: ''
  type: Spectral
  url: rules/cofide-rules.yml
- group: design
  href: https://artifacts.apis.io/cofide/vocabulary/cofide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cofide-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/cofide/cli/cofide-cli.yml
  title: ''
  type: CLI
  url: cli/cofide-cli.yml
- group: design
  href: https://artifacts.apis.io/cofide/conformance/cofide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cofide-conformance.yml
- group: other
  href: https://artifacts.apis.io/cofide/hosts/cofide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cofide-hosts.yml
- group: other
  href: https://artifacts.apis.io/cofide/vendors/cofide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cofide-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cofide
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cofide.dev/workloads/quickstart/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cofide.dev/
- group: auth
  href: https://artifacts.apis.io/cofide/security/cofide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cofide.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cofide.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cofide.dev
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://cofide.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Cofide provides an open‑standards workload identity platform that secures application workloads and AI agents across cloud environments. By issuing short‑lived, cryptographically verified identities, Cofide eliminates static secrets such as API keys and service‑account tokens, reducing breach risk and simplifying compliance. The platform integrates with SPIFFE, SPIRE, OAuth and OIDC, offering visibility, control, and automated credential rotation for Kubernetes, service meshes and multi‑cloud deployments. It aims to address the growing non‑human identity crisis in modern cloud‑native architectures.
image: https://cdn.prod.website-files.com/693703b6db45da65df51cfc0/699dbdb2f13b24e60e04a242_Cofide_open-graph.png
layout: provider
modified: '2026-12-14'
name: Cofide
nav: Providers
network: true
overview: 'Cofide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Security, Cloud, Artificial Intelligence, and Workload.


  The Cofide catalog on APIs.io includes 1 Spectral governance ruleset.


  Cofide''s developer surface includes CLI, getting-started guide, documentation, API reference, and 9 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Cofide API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: cofide-rules
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.99
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 21.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cofide Domain Security
  slug: cofide-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cofide
tags:
- Identity
- Security
- Cloud
- Artificial Intelligence
- Workload
website: https://cofide.io
---
