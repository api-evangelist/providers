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
  href: https://artifacts.apis.io/ironledgerai/hosts/ironledgerai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ironledgerai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironledgerai/vendors/ironledgerai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ironledgerai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ironledger.ai/tos
- group: company
  title: ''
  type: Blog
  url: https://www.ironledger.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ironledger.ai/
- group: auth
  href: https://artifacts.apis.io/ironledgerai/security/ironledgerai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironledgerai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ironledger.ai
coverage:
  checked: '2026-12-23'
  detail: All attempted OpenAPI spec URLs on the provider's hosts returned 404 and no API documentation site was found.
  evidence:
  - status: 404
    url: https://api.ironledger.ai/openapi.json
  - status: 404
    url: https://app.ironledger.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: IronLedger provides an AI‑driven platform that automates expense management by capturing, coding, and allocating credit‑card receipts, saving businesses over 100 hours per month on accounts payable tasks. The service streamlines invoice processing, integrates with accounting systems, and offers a dashboard for financial oversight, aiming to reduce manual data entry and improve financial accuracy.
image: https://ironledger.ai/opengraph.png
layout: provider
modified: '2026-12-17'
name: IronLedger.ai
nav: Providers
network: true
overview: 'IronLedger.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Expense Management, Automation, and Fintech.


  IronLedger.ai''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.7
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: IronLedger.ai Domain Security
  slug: ironledgerai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ironledgerai
tags:
- Company
- Artificial Intelligence
- Expense Management
- Automation
- Fintech
website: https://ironledger.ai
---
