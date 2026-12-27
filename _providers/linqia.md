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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/linqia/llms/linqia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linqia-llms.txt
- group: agent
  href: https://artifacts.apis.io/linqia/well-known/linqia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linqia-well-known.yml
- group: other
  href: https://artifacts.apis.io/linqia/hosts/linqia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linqia-hosts.yml
- group: other
  href: https://artifacts.apis.io/linqia/vendors/linqia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linqia-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/linqia
- group: auth
  href: https://artifacts.apis.io/linqia/security/linqia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linqia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linqia.com/
coverage:
  checked: '2026-12-06'
  detail: Access to documentation at https://talentpartner.linqia.com/docs returns HTTP 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://talentpartner.linqia.com/docs
  reason: auth-required
  state: gated
created: '2026-12-05'
description: Linqia is a leading independent influencer marketing agency founded in 2012. It provides AI-powered influencer marketing services for enterprise brands, offering a proprietary technology platform called Resonate to plan, execute and measure campaigns across creators and partners.
image: https://www.linqia.com/wp-content/uploads/2023/01/Thumnail_320x180_Linqia.png
layout: provider
modified: '2026-12-05'
name: Linqia
nav: Providers
network: true
overview: Linqia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Artificial Intelligence, Advertising, and Enterprise.
random_paper: 38
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.83
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 55.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linqia/linqia-2026-12-08T224847.png
security:
- kind: domain-security
  name: Linqia Domain Security
  slug: linqia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: linqia
tags:
- Company
- Influencer Marketing
- Artificial Intelligence
- Advertising
- Enterprise
website: https://www.linqia.com/
---
