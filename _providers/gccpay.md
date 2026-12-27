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
  href: https://artifacts.apis.io/gccpay/hosts/gccpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gccpay-hosts.yml
- group: build
  href: https://artifacts.apis.io/gccpay/packages/gccpay-packages.yml
  title: ''
  type: SDKs
  url: packages/gccpay-packages.yml
- group: build
  href: https://artifacts.apis.io/gccpay/packages/gccpay-packages.yml
  title: ''
  type: Packages
  url: packages/gccpay-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payriff.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PayRiff
- group: auth
  href: https://artifacts.apis.io/gccpay/security/gccpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gccpay-domain-security.yml
- group: other
  title: ''
  type: Image
  url: https://payriff.com/assets/images/1200x630.png
- group: company
  title: ''
  type: Website
  url: https://payriff.com/
coverage:
  checked: '2026-10-27'
  detail: The provider's homepage and /docs return HTML shells with no machine‑readable OpenAPI or other contracts.
  evidence:
  - status: 200
    url: https://gccpay.sa/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: GCCPAY offers a digital payment platform enabling online merchants to accept and manage payments securely and at scale. Their APIs provide tools for transaction processing, settlement, recurring billing, fraud detection, and reporting, aimed at simplifying e‑commerce payment workflows for businesses of all sizes.
image: https://payriff.com/assets/images/1200x630.png
layout: provider
modified: '2026-10-26'
name: GCCPAY
nav: Providers
network: true
overview: 'GCCPAY is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, E-Commerce, and Fintech.


  GCCPAY''s developer surface includes documentation and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 5.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 39.3
    operational_transparency: 4.8
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gccpay/gccpay-2026-11-03T132531.png
security:
- kind: domain-security
  name: GCCPAY Domain Security
  slug: gccpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gccpay
tags:
- Company
- Payments
- E-Commerce
- Fintech
website: https://payriff.com/
---
