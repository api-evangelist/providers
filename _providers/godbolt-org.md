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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Compiler Explorer providing compilation, language, and library listings via MCP.
  name: Compiler Explorer API
  slug: compiler-explorer-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/godbolt-org/hosts/godbolt-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/godbolt-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/godbolt-org/vendors/godbolt-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/godbolt-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/godbolt-org/security/godbolt-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/godbolt-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://godbolt.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/compiler-explorer
created: '2026-11-10'
description: Compiler Explorer (godbolt.org) is an interactive online compiler explorer that lets users write source code in many programming languages and view the generated assembly, intermediate representation, and other compiler outputs in real time. It supports a wide range of compilers, versions, and options, providing features such as side‑by‑side comparison, diff view, and integration with tools like Compiler Explorer plugins. The service is open‑source, community‑driven, and widely used for learning, debugging, and performance analysis across C++, Rust, Go, and many other languages.
image: https://github.com/compiler-explorer/infra/blob/main/logo/favicon.png?raw=true
layout: provider
modified: '2026-11-10'
name: Compiler Explorer
nav: Providers
network: true
overview: Compiler Explorer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Compilers, Explorer, Assembly, Open Source, and Education.
random_paper: 0
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 7.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/godbolt-org/godbolt-org-2026-12-08T212658.png
security:
- kind: domain-security
  name: Compiler Explorer Domain Security
  slug: godbolt-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: godbolt-org
tags:
- Compilers
- Explorer
- Assembly
- Open Source
- Education
- Company
website: https://godbolt.org/
---
