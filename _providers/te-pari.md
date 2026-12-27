---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Documentation, Instruction Manuals & Guides
  name: Te Pari API
  slug: te-pari-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/te-pari/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/te-pari/hosts/te-pari-hosts.yml
  title: ''
  type: Hosts
  url: hosts/te-pari-hosts.yml
- group: other
  href: https://artifacts.apis.io/te-pari/vendors/te-pari-vendors.yml
  title: ''
  type: Vendors
  url: vendors/te-pari-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tepari.com/nz/pages/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tepari.com/nz/pages/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.tepari.com/nz/media/
- group: auth
  href: https://artifacts.apis.io/te-pari/security/te-pari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/te-pari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tepari.com/nz/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tepari.com/nz/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.tepari.com/nz/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.tepari.com/nz/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tepari.com/nz/
- group: commercial
  href: https://artifacts.apis.io/te-pari/terms/te-pari-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/te-pari-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/te-pari/privacy/te-pari-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/te-pari-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/te-pari/eligibility/te-pari-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/te-pari-eligibility.yml
coverage:
  checked: '2026-10-28'
  detail: The public documentation at https://www.tepari.com/nz/docs/ provides manuals but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.tepari.com/nz/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Te Pari designs and manufactures world‑leading livestock handling equipment in Oamaru, New Zealand. Their product range includes cattle yards, crushes, sheep handling systems, dosing guns, EID readers and weighing platforms, offering integrated solutions that improve safety, efficiency and profitability for farms. With over four decades of experience, Te Pari combines robust hot‑dip galvanised steel construction with modern technology to deliver durable, reliable equipment for the global agricultural sector.
image: https://f7gh3hsz.twic.pics/images/cms/images/00-System/handbook.png
layout: provider
modified: '2026-10-28'
name: Te Pari
nav: Providers
network: true
overview: 'Te Pari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Livestock, Equipment, New Zealand, and Agriculture.


  Te Pari''s developer surface includes documentation, engineering blog, support, getting-started guide, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.17
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    conformance: unknown
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/te-pari/te-pari-2026-11-03T144348.png
security:
- kind: authentication
  name: Te Pari Authentication
  slug: te-pari-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Te Pari Domain Security
  slug: te-pari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: te-pari
tags:
- Company
- Livestock
- Equipment
- New Zealand
- Agriculture
website: https://www.tepari.com/nz/
---
