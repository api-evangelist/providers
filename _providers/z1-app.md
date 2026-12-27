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
  href: https://artifacts.apis.io/z1-app/hosts/z1-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/z1-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/z1-app/vendors/z1-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/z1-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/z1-app/security/z1-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/z1-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://z1.app/
- group: other
  title: NG.CASH
  type: Successor
  url: https://www.ng.cash/
coverage:
  checked: '2026-12-24'
  detail: z1.app serves only a GitHub Pages farewell notice 'Z1 agora é NG.CASH' telling customers to move to the NG.CASH app, every linked policy page 404s, and api.z1.app answers 403 to every path with no documentation anywhere.
  evidence:
  - status: 200
    url: https://z1.app/
  - status: 404
    url: https://www.z1.app/privacidade
  - status: 404
    url: https://www.z1.app/termos-de-uso
  - status: 404
    url: https://z1.app/llms.txt
  - status: 403
    url: https://api.z1.app/
  reason: defunct
  state: none
created: '2026-12-24'
description: Z1 (Z1 Instituição de Pagamento Ltda., CNPJ 35.810.871/0001-55) was a Brazilian Y Combinator-backed digital account and payment institution aimed at Gen Z teenagers. The z1.app site now carries only a farewell notice ('Z1 agora é NG.CASH') stating that Z1 joined NG.CASH and that customer accounts and balances move to NG.CASH. Z1 published no public developer program, API documentation or machine-readable contract.
layout: provider
modified: '2026-12-24'
name: Z1
nav: Providers
network: true
overview: Z1 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Digital Banking, and Brazil.
random_paper: 17
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.69
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Z1 Domain Security
  slug: z1-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: z1-app
tags:
- Company
- Fintech
- Payments
- Digital Banking
- Brazil
- Defunct
website: https://z1.app/
---
