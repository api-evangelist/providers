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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Definely's platform, as described on the Technology page. No machine‑readable contract was found.
  name: Definely API
  slug: definely-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/definely/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/definely/changelog/definely-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/definely-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.definely.com/
- group: agent
  href: https://artifacts.apis.io/definely/llms/definely-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/definely-llms.txt
- group: agent
  href: https://artifacts.apis.io/definely/well-known/definely-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/definely-well-known.yml
- group: other
  href: https://artifacts.apis.io/definely/hosts/definely-hosts.yml
  title: ''
  type: Hosts
  url: hosts/definely-hosts.yml
- group: other
  href: https://artifacts.apis.io/definely/vendors/definely-vendors.yml
  title: ''
  type: Vendors
  url: vendors/definely-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.definely.com/news-categories/news
- group: other
  title: ''
  type: Leadership
  url: https://www.definely.com/team/myla-cox
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.definely.com/releases/
- group: auth
  href: https://artifacts.apis.io/definely/security/definely-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/definely-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/definely/security/definely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/definely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.definely.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.definely.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://www.definely.com/technology
- group: start
  title: ''
  type: GettingStarted
  url: https://www.definely.com/book-demo
- group: company
  title: ''
  type: Blog
  url: https://www.definely.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.definely.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.definely.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.definely.com
- group: operate
  title: ''
  type: Support
  url: https://help.definely.com
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.definely.com
  - status: 403
    url: https://equityzen.com/company/definely
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Definely provides an AI‑powered platform that reviews complex legal contracts, automatically identifying undefined terms, inconsistencies, and deviations from standard clauses. It integrates with document management systems and major word processors, offering real‑time suggestions, tracked changes, and comprehensive issue reports to help lawyers ensure accuracy and compliance across large agreements.
image: https://cdn.prod.website-files.com/6a69aff2afd7eaa4b550bb00/6a69aff2afd7eaa4b550c180_215db3dcf24c5178a3379c4fb49921dc_open%20graph.jpg
layout: provider
modified: '2026-11-30'
name: Definely
nav: Providers
network: true
overview: 'Definely is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Legal Tech, Contract Review, and Document Automation.


  Definely''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, support, and 15 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 23.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.8
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 67.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Definely Domain Security
  slug: definely-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Definely Trust Center
  slug: definely-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: definely
tags:
- Company
- Artificial Intelligence
- Legal Tech
- Contract Review
- Document Automation
website: https://www.definely.com
---
