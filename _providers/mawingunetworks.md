---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mawingunetworks/plans/mawingunetworks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mawingunetworks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mawingunetworks/conformance/mawingunetworks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mawingunetworks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mawingunetworks/llms/mawingunetworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mawingunetworks-llms.txt
- group: agent
  href: https://artifacts.apis.io/mawingunetworks/well-known/mawingunetworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mawingunetworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/mawingunetworks/hosts/mawingunetworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mawingunetworks-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mawingu.co/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mawingu.co/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://mawingu.co/news/
- group: other
  title: ''
  type: Leadership
  url: https://mawingu.co/team/
- group: company
  title: ''
  type: Blog
  url: https://mawingu.co/blog/why-we-go-the-extra-mile-for-our-customers/
- group: auth
  href: https://artifacts.apis.io/mawingunetworks/security/mawingunetworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mawingunetworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mawingu.co
- group: docs
  title: ''
  type: Documentation
  url: https://mawingu.co/about/
coverage:
  checked: '2026-12-15'
  detail: The provider's website and documentation contain no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://mawingu.co
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Mawingu Networks Ltd provides affordable, unlimited internet connectivity across Kenya, focusing on rural and peri‑urban communities. Since 2012 the company has expanded coverage to over 30 counties, serving more than 80,000 customers with home Wi‑Fi, fiber and business broadband solutions. Mawingu emphasizes digital inclusion, offering affordable plans, 24/7 support, and community initiatives such as the Mawingu Foundation, which delivers internet‑enabled education and training. The company aims to open opportunities for individuals, families, and businesses through reliable, high‑speed internet access.
image: https://mawingu.co/wp-content/webpc-passthru.php?src=https://mawingu.co/wp-content/uploads/2023/05/Mawingu-Logo.png&nocache=1
layout: provider
modified: '2026-12-15'
name: Mawingu
nav: Providers
network: true
overview: 'Mawingu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internet, Kenya, Rural, and Connectivity.


  Mawingu''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Mawingu Plans Pricing
  plan_count: 3
  slug: mawingunetworks-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mawingu Domain Security
  slug: mawingunetworks-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mawingunetworks
tags:
- Company
- Internet
- Kenya
- Rural
- Connectivity
website: https://mawingu.co
---
