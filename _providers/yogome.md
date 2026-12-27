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
  href: https://artifacts.apis.io/yogome/hosts/yogome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yogome-hosts.yml
- group: other
  href: https://artifacts.apis.io/yogome/vendors/yogome-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yogome-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yogome/security/yogome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yogome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yogome.co
coverage:
  checked: '2026-12-18'
  detail: The provider's main website https://yogome.com returns a 403 bot protection page, preventing access to any documentation.
  evidence:
  - status: 403
    url: https://yogome.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Yogome creates engaging educational games for children, offering interactive digital experiences that combine fun with learning. Their platform provides a variety of themed games designed to develop skills such as problem‑solving, creativity, and knowledge across subjects. By blending playful elements with educational content, Yogome aims to make learning exciting and accessible for kids of all ages, encouraging curiosity and development through technology.
layout: provider
modified: '2026-12-18'
name: Yogome
nav: Providers
network: true
overview: Yogome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Games, Kids, and Learning.
random_paper: 16
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.76
      facet: regulatory
      mean: 18.4
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yogome Domain Security
  slug: yogome-domain-security
  summary_line: TLSv1.3
slug: yogome
tags:
- Company
- Education
- Games
- Kids
- Learning
website: https://yogome.co
---
