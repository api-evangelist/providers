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
api_count: 1
apis:
- description: PolyActiva provides a developer API (if any) documented on their site.
  name: PolyActiva API
  slug: polyactiva-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/polyactiva/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/polyactiva/well-known/polyactiva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polyactiva-well-known.yml
- group: other
  href: https://artifacts.apis.io/polyactiva/hosts/polyactiva-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polyactiva-hosts.yml
- group: other
  href: https://artifacts.apis.io/polyactiva/vendors/polyactiva-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polyactiva-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://polyactiva.com/news/
- group: auth
  href: https://artifacts.apis.io/polyactiva/security/polyactiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polyactiva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polyactiva.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polyactiva.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polyactiva.com/terms-of-use/
- group: company
  title: ''
  type: About
  url: https://polyactiva.com/about/
- group: other
  title: ''
  type: Team
  url: https://polyactiva.com/team/
- group: operate
  title: ''
  type: Contact
  url: https://polyactiva.com/contact/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://polyactiva.com
  - status: 403
    url: https://equityzen.com/company/polyactiva
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Polyactiva is a biotech company focused on delivering the future of ophthalmic medicine. It develops unique biodegradable implants with sustained drug delivery to improve patient outcomes for ophthalmic diseases such as glaucoma. The company aims to enhance quality of life through innovative technology and a robust pipeline of products and collaborations.
layout: provider
modified: '2026-12-19'
name: Polyactiva
nav: Providers
network: true
overview: Polyactiva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Ophthalmology, Medical Devices, Implants, and Drug Delivery.
random_paper: 4
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.08
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 10.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Polyactiva Domain Security
  slug: polyactiva-domain-security
  summary_line: TLSv1.3 · DMARC
slug: polyactiva
tags:
- Biotechnology
- Ophthalmology
- Medical Devices
- Implants
- Drug Delivery
website: https://polyactiva.com
---
