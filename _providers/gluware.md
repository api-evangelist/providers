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
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gluware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gluware/well-known/gluware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gluware-well-known.yml
- group: other
  href: https://artifacts.apis.io/gluware/hosts/gluware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gluware-hosts.yml
- group: other
  href: https://artifacts.apis.io/gluware/vendors/gluware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gluware-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.gluware.com/auth/sign-in?returnPath=%2F
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gluware
- group: auth
  href: https://artifacts.apis.io/gluware/security/gluware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gluware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gluware.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.gluware.com
- group: docs
  title: ''
  type: APIReference
  url: https://gluware.com/gluapi/
- group: docs
  title: ''
  type: Documentation
  url: https://gluware.com/gluware-platform-overview/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://gluware.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gluware provides intelligent network automation solutions that enable enterprises to model, orchestrate, and manage complex network environments across multi‑vendor infrastructures. Their platform leverages AI‑assisted automation, continuous compliance, and real‑time device inventory to simplify configuration intent, drift management, and lifecycle operations, helping organizations reduce manual effort and accelerate network change.
image: https://gluware.com/wp-content/uploads/2025/11/gluware-ai-social-image.jpg
layout: provider
modified: '2026-12-02'
name: Gluware
nav: Providers
network: true
overview: 'Gluware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Network Automation, Artificial Intelligence, Cloud, and Infrastructure.


  Gluware''s developer surface includes support, API reference, documentation, and 8 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 9.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gluware/gluware-2026-12-08T212601.png
security:
- kind: domain-security
  name: Gluware Domain Security
  slug: gluware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gluware
tags:
- Company
- Network Automation
- Artificial Intelligence
- Cloud
- Infrastructure
website: https://gluware.com
---
