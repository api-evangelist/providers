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
- description: API referenced on the company site, but no machine‑readable contract discovered.
  name: VR API
  slug: vr-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/the-virtual-reality-company/hosts/the-virtual-reality-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-virtual-reality-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-virtual-reality-company/vendors/the-virtual-reality-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-virtual-reality-company-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-virtual-reality-company/security/the-virtual-reality-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-virtual-reality-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thevrcompany.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thevrcompany.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.thevrcompany.com/terms-of-use
coverage:
  checked: '2026-12-24'
  detail: The provider's website returns a JavaScript shell and no machine‑readable API documentation was found.
  evidence:
  - status: 200
    url: https://www.thevrcompany.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-23'
description: The Virtual Reality Company (VRC) is a content studio and production company that creates immersive virtual reality experiences, including location‑based attractions like Jurassic World VR Expedition™ and narrative series such as Raising a Rukus. Founded in 2014 by Oscar‑winning production designer Robert Stromberg, VRC combines award‑winning storytelling, cutting‑edge technology, and world‑class artistic talent to deliver VR experiences for entertainment, education, and enterprise audiences worldwide. The company operates from Marina Del Rey, California, and collaborates with partners across the entertainment and technology sectors to push the boundaries of immersive media.
image: http://static1.squarespace.com/static/54b462aae4b02619740e3e1a/t/5b14eded6d2a735db8b49c65/1528098286832/VRC_Social.png?format=1500w
layout: provider
modified: '2026-12-23'
name: The Virtual Reality Company
nav: Providers
network: true
overview: The Virtual Reality Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Entertainment, Immersive Media, and Location-based.
random_paper: 32
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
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
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Virtual Reality Company Domain Security
  slug: the-virtual-reality-company-domain-security
  summary_line: TLSv1.3 · HSTS
slug: the-virtual-reality-company
tags:
- Company
- Virtual Reality
- Entertainment
- Immersive Media
- Location-based
website: https://www.thevrcompany.com/
---
