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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/approval-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://approval.studio/security/
- group: agent
  href: https://artifacts.apis.io/approval-studio/llms/approval-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/approval-studio-llms.txt
- group: other
  href: https://artifacts.apis.io/approval-studio/hosts/approval-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/approval-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/approval-studio/vendors/approval-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/approval-studio-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.approval.studio/account/login
- group: auth
  href: https://artifacts.apis.io/approval-studio/security/approval-studio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/approval-studio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/approval-studio/security/approval-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/approval-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://approval.studio/
- group: other
  href: https://artifacts.apis.io/approval-studio/compliance/approval-studio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/approval-studio-compliance.yml
coverage:
  checked: '2026-11-01'
  detail: The public website is HTML with no machine‑readable API spec and all attempts to fetch OpenAPI files returned redirects or 404s.
  evidence:
  - status: 301
    url: https://approval.studio/openapi.json
  - status: 301
    url: https://approval.studio/api/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Approval Studio provides modern artwork and design approval software that streamlines the sign‑off process for creative teams. Users can markup designs, compare versions, and proof online with clients, while AI‑driven reporting automates feedback collection. The platform supports fast collaboration, version control, and secure client portals, helping brands accelerate time‑to‑market for marketing assets.
image: https://approval.studio/wp-content/uploads/2025/09/Gallery-Images-Approval-Studio.jpg
layout: provider
modified: '2026-11-01'
name: Approval Studio
nav: Providers
network: true
overview: Approval Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artwork, Design, Approval, Collaboration, and Artificial Intelligence.
random_paper: 18
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/approval-studio/approval-studio-2026-12-08T192612.png
security:
- kind: domain-security
  name: Approval Studio Domain Security
  slug: approval-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Approval Studio Trust Center
  slug: approval-studio-trust-center
  summary_line: ISO 27001, PCI DSS
slug: approval-studio
tags:
- Artwork
- Design
- Approval
- Collaboration
- Artificial Intelligence
website: https://approval.studio/
---
