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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP- und REST-Schnittstellen für öffentliche Profile und OAuth-autorisierten Eigentümerzugriff.
  name: Person Work API
  slug: person-work-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/person-work/well-known/person-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/person-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/person-work/hosts/person-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/person-work-hosts.yml
- group: other
  href: https://artifacts.apis.io/person-work/vendors/person-work-vendors.yml
  title: ''
  type: Vendors
  url: vendors/person-work-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://person.work/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://person.work/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://person.work/onboarding/agent
- group: auth
  href: https://artifacts.apis.io/person-work/security/person-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/person-work-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://person.work/
- group: company
  title: ''
  type: Blog
  url: https://person.work/en/blog
- group: docs
  title: ''
  type: Documentation
  url: https://person.work/standard/career-record
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://person.work/datenschutz
- group: commercial
  title: ''
  type: Legal
  url: https://person.work/impressum
coverage:
  checked: '2026-11-20'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://person.work/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: person.work is a non‑commercial goodwill project operated by Entwicklerherz GmbH. It provides a conversational CV maintenance platform where freelancers and IT consultants can import, update, and export their professional profiles using AI agents like Claude, ChatGPT, or Codex. The service emphasizes user control, privacy, and open data formats, offering transparent handling of personal career records without ads or data sales.
image: https://person.work/opengraph-image-1tixr7?9d87054ae6eb9c0e
layout: provider
modified: '2026-11-20'
name: Entwicklerherz GmbH
nav: Providers
network: true
overview: 'Entwicklerherz GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CV, Artificial Intelligence, Open Data, Privacy, and Goodwill.


  Entwicklerherz GmbH''s developer surface includes getting-started guide, engineering blog, documentation, legal docs, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 13.3
      score: 5.5
      weight: 0.15
    base: 16.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entwicklerherz GmbH Domain Security
  slug: person-work-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: person-work
tags:
- CV
- Artificial Intelligence
- Open Data
- Privacy
- Goodwill
website: https://person.work/
---
