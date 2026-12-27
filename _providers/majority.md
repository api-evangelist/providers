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
api_count: 1
apis:
- description: Public API documented on developer portal
  name: MAJORITY API
  slug: majority-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/majority/plans/majority-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/majority-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/majority/llms/majority-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/majority-llms.txt
- group: other
  href: https://artifacts.apis.io/majority/hosts/majority-hosts.yml
  title: ''
  type: Hosts
  url: hosts/majority-hosts.yml
- group: other
  href: https://artifacts.apis.io/majority/vendors/majority-vendors.yml
  title: ''
  type: Vendors
  url: vendors/majority-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.majority.com/
- group: auth
  href: https://artifacts.apis.io/majority/security/majority-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/majority-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://majority.com/en
coverage:
  checked: '2026-12-15'
  detail: Developer portal returns HTML pages for OpenAPI endpoints, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://dev.majority.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: MAJORITY provides an all‑in‑one mobile banking platform for international migrants, offering U.S. bank accounts, debit and credit cards, money transfers, mobile top‑ups and international calling. The service partners with Axiom Bank and WebBank, is FDIC‑insured for deposit products, and complies with U.S. financial regulations. It aims to simplify cross‑border financial life for newcomers, with transparent fees and a technology‑focused approach.
image: https://majority.imgix.net/web-assets/meta/og.png
layout: provider
modified: '2026-12-15'
name: MAJORITY
nav: Providers
network: true
overview: 'MAJORITY is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Debit Cards, Credit Cards, Money Transfer, and International Calling.


  MAJORITY''s developer surface includes documentation and 6 more developer resources.'
plans:
- name: MAJORITY Plans Pricing
  plan_count: 2
  slug: majority-plans-pricing
random_paper: 39
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.71
      facet: regulatory
      mean: 20.4
      score: 2.3
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MAJORITY Domain Security
  slug: majority-domain-security
  summary_line: TLSv1.3 · DMARC
slug: majority
tags:
- Banking
- Debit Cards
- Credit Cards
- Money Transfer
- International Calling
- Mobile Top‑ups
- Membership
website: https://majority.com/en
---
