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
- group: auth
  href: https://artifacts.apis.io/ketteq/well-known/ketteq-go-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ketteq-go-security.txt
- group: agent
  href: https://artifacts.apis.io/ketteq/well-known/ketteq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ketteq-well-known.yml
- group: other
  href: https://artifacts.apis.io/ketteq/hosts/ketteq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ketteq-hosts.yml
- group: other
  href: https://artifacts.apis.io/ketteq/vendors/ketteq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ketteq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ketteq.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ketteq.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ketteq.com/releases
- group: company
  title: ''
  type: Blog
  url: https://www.ketteq.com/ketteqandsalesforce/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ketteq.com/
- group: auth
  href: https://artifacts.apis.io/ketteq/security/ketteq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ketteq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ketteq.com
coverage:
  checked: '2026-12-05'
  detail: The website provides no developer or API documentation and no public contract was found.
  evidence:
  - status: 200
    url: https://www.ketteq.com
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: ketteQ offers AI‑driven supply chain planning and management software, branded as Quintus, that orchestrates planning, execution, and fulfillment across existing ERP and planning platforms. The solution provides real‑time answers to supply chain questions, integrates with systems such as Salesforce, SAP IBP, Kinaxis, and delivers decision intelligence for supply chain leaders.
image: https://cdn.prod.website-files.com/66f30b1494a041cfe4da7dbd/67181a62a260173d4834d636_ketteq-open-graph.avif
layout: provider
modified: '2026-12-05'
name: ketteQ
nav: Providers
network: true
overview: 'ketteQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain Planning, Artificial Intelligence, Orchestration, Integration, and Decision Intelligence.


  ketteQ''s developer surface includes changelog, engineering blog, documentation, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ketteq/ketteq-2026-12-08T222646.png
security:
- kind: domain-security
  name: ketteQ Domain Security
  slug: ketteq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ketteq
tags:
- Supply Chain Planning
- Artificial Intelligence
- Orchestration
- Integration
- Decision Intelligence
website: https://www.ketteq.com
---
