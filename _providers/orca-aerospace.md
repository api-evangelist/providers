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
  href: https://artifacts.apis.io/orca-aerospace/hosts/orca-aerospace-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orca-aerospace-hosts.yml
- group: other
  href: https://artifacts.apis.io/orca-aerospace/vendors/orca-aerospace-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orca-aerospace-vendors.yml
- group: auth
  href: https://artifacts.apis.io/orca-aerospace/security/orca-aerospace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orca-aerospace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orcaaerospace.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.orcaaerospace.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.orcaaerospace.com/team
- group: operate
  title: ''
  type: Contact
  url: https://www.orcaaerospace.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orcaaerospace.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orcaaerospace.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.orcaaerospace.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orcaaerospace
coverage:
  checked: '2026-12-23'
  detail: Orca Aerospace sells onboard satellite-autonomy flight software through technical briefings; www.orcaaerospace.com (a Webflow marketing site whose sitemap lists only technology, team, newsroom, contact and legal pages) links no docs, API reference, SDK or spec, /docs and /developers return 404, and its GitHub org OrcaAerospace holds no public repos.
  evidence:
  - status: 200
    url: https://www.orcaaerospace.com/technology
  - status: 200
    url: https://www.orcaaerospace.com/sitemap.xml
  - status: 404
    url: https://www.orcaaerospace.com/docs
  - status: 404
    url: https://www.orcaaerospace.com/developers
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Orca Aerospace, Inc. builds onboard autonomy software that puts an AI mission operator on a satellite''s existing flight computer: operators set the mission intent in plain language and Orca plans, checks every command against deterministic guardrails, handles anomalies between ground passes, and reports back at the next pass. Backed by Y Combinator and founded by guidance, navigation and control engineers from Lockheed Martin Space and MIT. The company sells the software through technical briefings and publishes no public developer API, SDK or documentation.'
image: https://cdn.prod.website-files.com/6af30f5166187eb7c88cb5fd/6b10f9e954fdf3e48829233c_Open%20Graph.png
layout: provider
modified: '2026-12-23'
name: Orca Aerospace
nav: Providers
network: true
overview: Orca Aerospace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Satellite, Space, and Autonomy.
random_paper: 13
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.33
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orca Aerospace Domain Security
  slug: orca-aerospace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orca-aerospace
tags:
- Company
- Aerospace
- Satellite
- Space
- Autonomy
- Artificial Intelligence
- Flight Software
website: https://www.orcaaerospace.com/
---
