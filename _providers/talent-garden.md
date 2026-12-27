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
- description: API reference for Talent Garden services as documented
  name: Talent Garden API
  slug: talent-garden-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/talent-garden/hosts/talent-garden-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/talent-garden-hosts.yml
- group: other
  href: https://artifacts.apis.io/talent-garden/vendors/talent-garden-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/talent-garden-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://talentgarden.com/it/corporate-transformation/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://docs.talentgarden.com/
- group: auth
  href: https://artifacts.apis.io/talent-garden/security/talent-garden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talent-garden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talentgarden.com/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.talentgarden.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knowledge.talentgarden.com/en/kb/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://knowledge.talentgarden.com/en/kb/cookie-policy
- group: other
  title: ''
  type: Imprint
  url: https://talentgarden.com/en/imprint
coverage:
  checked: '2026-12-23'
  detail: Documentation at https://docs.talentgarden.com/ provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://docs.talentgarden.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Talent Garden is a European digital skills academy, coworking space provider, and corporate transformation partner. It offers a network of campuses across Europe, a catalog of master courses, and community resources to empower individuals and organizations in the digital economy.
layout: provider
modified: '2026-12-22'
name: Talent Garden
nav: Providers
network: true
overview: 'Talent Garden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Co-Working, Community, and Europe.


  Talent Garden''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talent Garden Domain Security
  slug: talent-garden-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: talent-garden
tags:
- Company
- Education
- Co-Working
- Community
- Europe
- Digital Skills
website: https://talentgarden.com/en/
---
