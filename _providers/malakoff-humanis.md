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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/malakoff-humanis/hosts/malakoff-humanis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/malakoff-humanis-hosts.yml
- group: other
  href: https://artifacts.apis.io/malakoff-humanis/vendors/malakoff-humanis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/malakoff-humanis-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.malakoffhumanis.com/media/29115/download?inline=
- group: auth
  href: https://artifacts.apis.io/malakoff-humanis/security/malakoff-humanis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malakoff-humanis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://malakoffhumanis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.malakoffhumanis.com/documentation/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.malakoffhumanis.com/mentions-legales/
coverage:
  checked: '2026-11-24'
  detail: Malakoff Humanis publishes only customer/member portals and a brochure Documentation page on malakoffhumanis.com; api.malakoffhumanis.com does not answer and contract discovery across 14 owned hosts found no OpenAPI, GraphQL, MCP, llms.txt or developer portal.
  evidence:
  - status: 200
    url: https://www.malakoffhumanis.com/documentation/
  - status: 410
    url: https://www.malakoffhumanis.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Malakoff Humanis is a French non-profit social protection group (groupe de protection sociale paritaire et mutualiste) providing supplementary retirement (Agirc-Arrco), health insurance, provident/death-and-disability cover and savings to companies, employees, self-employed workers and individuals in France. Its public sites (malakoffhumanis.com and its particulier/entreprise subdomains) are customer and member portals; no public developer program, API reference or machine-readable contract was found.
layout: provider
modified: '2026-11-24'
name: Malakoff Humanis
nav: Providers
network: true
overview: 'Malakoff Humanis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Health Insurance, Retirement, and Social Protection.


  Malakoff Humanis'' developer surface includes documentation and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.97
      facet: regulatory
      mean: 16.6
      score: 3.5
      weight: 0.15
    base: 8.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.28
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Malakoff Humanis Domain Security
  slug: malakoff-humanis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: malakoff-humanis
tags:
- Company
- Insurance
- Health Insurance
- Retirement
- Social Protection
- France
website: https://malakoffhumanis.com/
---
