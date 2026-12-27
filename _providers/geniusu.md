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
- group: design
  href: https://artifacts.apis.io/geniusu/conformance/geniusu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geniusu-conformance.yml
- group: other
  href: https://artifacts.apis.io/geniusu/hosts/geniusu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geniusu-hosts.yml
- group: other
  href: https://artifacts.apis.io/geniusu/vendors/geniusu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geniusu-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.geniusu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.geniusu.com/privacy
- group: auth
  href: https://artifacts.apis.io/geniusu/security/geniusu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geniusu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geniusu.com/
coverage:
  checked: '2026-12-02'
  detail: Documentation pages are SPA JavaScript apps with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.geniusu.com/clear
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: GeniusU, part of Genius Group Ltd, is a global platform for entrepreneur education and community. It offers micro‑degrees, mentorship, and networking through its GeniusU platform, serving over 4.3 million members. The company evolved from the Entrepreneurs Institute and operates as the ed‑tech subsidiary of Genius Group, headquartered in Singapore.
layout: provider
modified: '2026-12-02'
name: Genius Group
nav: Providers
network: true
overview: Genius Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Community, Certification, and Event.
random_paper: 8
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 9.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geniusu/geniusu-2026-12-08T211655.png
security:
- kind: domain-security
  name: Genius Group Domain Security
  slug: geniusu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: geniusu
tags:
- Education
- Community
- Certification
- Event
website: https://www.geniusu.com/
---
