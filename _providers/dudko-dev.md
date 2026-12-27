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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dudko-dev/mcp/dudko-dev-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/dudko-dev-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/dudko-dev/hosts/dudko-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dudko-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/dudko-dev/vendors/dudko-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dudko-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dudko-dev/security/dudko-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dudko-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dudko.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dudko-dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dudko.dev/privacy_policy.html
- group: other
  href: https://artifacts.apis.io/dudko-dev/privacy/dudko-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dudko-dev-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dudko-dev/agents
coverage:
  checked: '2026-10-29'
  detail: OpenAPI spec endpoint returned HTTP 526, indicating no machine‑readable spec is available.
  evidence:
  - status: 526
    url: https://api.dudko.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: I/E Siarhei Dudko is a software development company offering consulting, architecture, automation, and open‑source libraries. The site showcases an interactive 3D neural map of products and projects spanning AI assistants, fintech, e‑commerce, IoT, and more, highlighting expertise in modern software solutions.
image: https://dudko.dev/og.png
layout: provider
modified: '2026-10-29'
name: dudko-dev
nav: Providers
network: true
overview: dudko-dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Consulting, Artificial Intelligence, and Open Source.
random_paper: 19
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 10.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dudko-dev/dudko-dev-2026-11-03T131112.png
security:
- kind: domain-security
  name: dudko-dev Domain Security
  slug: dudko-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dudko-dev
tags:
- Company
- Software
- Consulting
- Artificial Intelligence
- Open Source
website: https://dudko.dev/
---
