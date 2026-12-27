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
- group: agent
  href: https://artifacts.apis.io/snapmint/llms/snapmint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapmint-llms.txt
- group: other
  href: https://artifacts.apis.io/snapmint/hosts/snapmint-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snapmint-hosts.yml
- group: other
  href: https://artifacts.apis.io/snapmint/vendors/snapmint-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/snapmint-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://snapmint.com/login
- group: auth
  href: https://artifacts.apis.io/snapmint/security/snapmint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapmint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snapmint.com
- group: docs
  title: ''
  type: Documentation
  url: https://snapmint.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snapmint.com/terms-and-conditions?seth=true
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snapmint.com/privacy-policy?seth=true
- group: operate
  title: ''
  type: Support
  url: https://snapmint.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://snapmint.com/faq
- group: other
  title: ''
  type: ForMerchants
  url: https://snapmint.com/for-merchants
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.snapmint.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Snapmint provides a buy‑now‑pay‑later (BNPL) platform that enables consumers in India to purchase a wide range of products—from electronics and appliances to fashion and health items—using easy EMI installments without needing a credit card. The service integrates with merchants, offering flexible payment options, and includes features such as a merchant portal, consumer dashboard, and support resources. Snapmint aims to simplify financing for everyday purchases, supporting both online and offline retail experiences across multiple categories.
layout: provider
modified: '2026-12-22'
name: Snapmint
nav: Providers
network: true
overview: 'Snapmint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Buy Now Pay Later, Fintech, Payments, E-Commerce, and India.


  Snapmint''s developer surface includes documentation, support, FAQ, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snapmint Domain Security
  slug: snapmint-domain-security
  summary_line: TLSv1.3 · DMARC
slug: snapmint
tags:
- Buy Now Pay Later
- Fintech
- Payments
- E-Commerce
- India
- Consumer Finance
website: https://snapmint.com
---
