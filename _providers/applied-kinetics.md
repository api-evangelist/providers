---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/applied-kinetics/hosts/applied-kinetics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/applied-kinetics-hosts.yml
- group: other
  href: https://artifacts.apis.io/applied-kinetics/vendors/applied-kinetics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/applied-kinetics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/applied-kinetics/security/applied-kinetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/applied-kinetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appliedkinetics.ai
- group: operate
  title: ''
  type: Contact
  url: https://appliedkinetics.ai/contact
- group: company
  title: ''
  type: Careers
  url: https://appliedkinetics.ai/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appliedkinetics.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appliedkinetics.ai/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://appliedkinetics.ai/cookies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/applied-kinetics-ai
- group: other
  title: ''
  type: X
  url: https://x.com/AppliedKinHQ
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/applied-kinetics
coverage:
  checked: '2026-12-09'
  detail: Applied Kinetics manufactures transformers, switchgear and chillers for data centers and sells them through a request-for-quote form; appliedkinetics.ai has no docs, developer or API pages (/docs, /developers, /api and /openapi.json all 404), its sitemap lists only marketing and legal pages, and api.appliedkinetics.ai does not resolve.
  evidence:
  - status: 200
    url: https://appliedkinetics.ai
  - status: 200
    url: https://appliedkinetics.ai/sitemap.xml
  - status: 404
    url: https://appliedkinetics.ai/docs
  - status: 404
    url: https://appliedkinetics.ai/developers
  - status: 404
    url: https://appliedkinetics.ai/openapi.json
  - status: 200
    url: https://appliedkinetics.ai/contact
  reason: not-a-software-company
  state: none
created: '2026-12-09'
description: Applied Kinetics is a San Francisco manufacturer of critical power and cooling equipment for data centers and energy builders, backed by Y Combinator (Fall 2026). It builds pad-mounted transformers, UL 891 low-voltage switchboards and packaged air-cooled chillers to each project's specifications, managing the work from technical requirements through production, factory testing, delivery and warranty support, with the stated aim of shortening equipment lead times. It sells through a request-for-quote process and publishes no developer program or public API.
image: https://appliedkinetics.ai/og.png?v=5
layout: provider
modified: '2026-12-09'
name: Applied Kinetics
nav: Providers
network: true
overview: Applied Kinetics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Energy, Manufacturing, and Industrial.
plans:
- name: Applied Kinetics Plans Pricing
  plan_count: 0
  slug: applied-kinetics-plans-pricing
random_paper: 38
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.61
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Applied Kinetics Domain Security
  slug: applied-kinetics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: applied-kinetics
tags:
- Company
- Data Center
- Energy
- Manufacturing
- Industrial
- Electrical Equipment
- Cooling
website: https://appliedkinetics.ai
---
