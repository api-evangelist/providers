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
api_count: 1
apis:
- description: LedgerBeaver provides an AI‑enhanced accounting platform with a developer reference at https://ledgerbeaver.com/docs. No machine‑readable OpenAPI, GraphQL, or other contract was discovered despite pro
  name: LedgerBeaver API
  slug: ledgerbeaver-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ledgerbeaver-com/hosts/ledgerbeaver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ledgerbeaver-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ledgerbeaver-com/vendors/ledgerbeaver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ledgerbeaver-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.ledgerbeaver.com/signup
- group: auth
  href: https://artifacts.apis.io/ledgerbeaver-com/security/ledgerbeaver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledgerbeaver-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ledgerbeaver.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ledgerbeaver.com/docs
- group: company
  title: ''
  type: About
  url: https://ledgerbeaver.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://ledgerbeaver.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ledgerbeaver.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ledgerbeaver.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://ledgerbeaver.com/contact
coverage:
  checked: '2026-11-15'
  detail: Docs are served as a JavaScript‑rendered SPA, and all attempted OpenAPI URLs returned HTML shells rather than JSON/YAML specs.
  evidence:
  - status: 200
    url: https://ledgerbeaver.com/openapi.json
  - status: 200
    url: https://ledgerbeaver.com/docs/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: LedgerBeaver provides AI‑enhanced accounting software for small businesses, bookkeepers, and finance teams. It automates bill capture, invoice matching, bank reconciliation, and general ledger management while keeping human oversight central. The platform integrates AI tools for smarter decision‑making but requires explicit approval for any posting, ensuring accountability. LedgerBeaver aims to reduce repetitive processing and give clear visibility into financial records, supporting compliance and audit trails. Founded by Christian Daniel Almiranez, the Texas‑based company focuses on transparent, human‑reviewed finance workflows.
image: https://ledgerbeaver.com/assets/beaver-head.png
layout: provider
modified: '2026-11-15'
name: LedgerBeaver
nav: Providers
network: true
overview: 'LedgerBeaver is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Artificial Intelligence, Finance, Bookkeeping, and Small Business.


  LedgerBeaver''s developer surface includes signup flow, documentation, pricing, support, and 7 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 14.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ledgerbeaver-com/ledgerbeaver-com-2026-12-08T224237.png
security:
- kind: domain-security
  name: LedgerBeaver Domain Security
  slug: ledgerbeaver-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ledgerbeaver-com
tags:
- Accounting
- Artificial Intelligence
- Finance
- Bookkeeping
- Small Business
website: https://ledgerbeaver.com/
---
