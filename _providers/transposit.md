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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/transposit/hosts/transposit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transposit-hosts.yml
- group: other
  href: https://artifacts.apis.io/transposit/vendors/transposit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transposit-vendors.yml
- group: build
  href: https://artifacts.apis.io/transposit/packages/transposit-packages.yml
  title: ''
  type: SDKs
  url: packages/transposit-packages.yml
- group: build
  href: https://artifacts.apis.io/transposit/packages/transposit-packages.yml
  title: ''
  type: Packages
  url: packages/transposit-packages.yml
- group: auth
  href: https://artifacts.apis.io/transposit/security/transposit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transposit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transposit.com
coverage:
  checked: '2026-12-23'
  detail: The provider's website returns HTML without any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.transposit.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Transposit provides a low‑code automation platform that enables developers and IT teams to build, run, and share integrations and workflows across cloud services, on‑premise systems, and APIs. The company focuses on simplifying complex automation tasks, offering a visual interface, reusable components, and AI‑assisted suggestions to accelerate development. Historically, Transposit served enterprises seeking to streamline operations, and its technology has been licensed to Harness following the company’s closure.
layout: provider
modified: '2026-12-23'
name: Transposit
nav: Providers
network: true
overview: Transposit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Low-Code, Integration, and Artificial Intelligence.
random_paper: 31
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transposit Domain Security
  slug: transposit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transposit
tags:
- Company
- Automation
- Low-Code
- Integration
- Artificial Intelligence
website: https://www.transposit.com
---
