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
- description: Developer portal for NewHaptics providing access to haptic device APIs.
  name: NewHaptics API
  slug: newhaptics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/newhaptics/hosts/newhaptics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newhaptics-hosts.yml
- group: other
  href: https://artifacts.apis.io/newhaptics/vendors/newhaptics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newhaptics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.newhaptics.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.newhaptics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.newhaptics.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/newhaptics
- group: auth
  href: https://artifacts.apis.io/newhaptics/security/newhaptics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newhaptics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.newhaptics.com/
coverage:
  checked: '2026-12-16'
  detail: Portal pages return HTML shells and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://portal.newhaptics.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: NewHaptics is a technology company focused on creating tactile feedback solutions that enable blind and visually impaired individuals to access digital information through touch. Their mission is to increase education and employment opportunities by developing affordable haptic devices and software that translate visual content into tactile experiences. The company provides a codex platform, educational resources, and a range of haptic products aimed at improving accessibility across devices and applications.
image: https://cdn.prod.website-files.com/5c828fe52301c335b40dd5fa/65f47a5a98a4684d6c336e18_NewHaptics_graph.png
layout: provider
modified: '2026-12-16'
name: NewHaptics
nav: Providers
network: true
overview: 'NewHaptics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Accessibility, Haptics, and Blindness.


  NewHaptics'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 18.4
      score: 2.8
      weight: 0.15
    base: 8.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NewHaptics Domain Security
  slug: newhaptics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newhaptics
tags:
- Company
- Technology
- Accessibility
- Haptics
- Blindness
- Education
website: https://www.newhaptics.com/
---
