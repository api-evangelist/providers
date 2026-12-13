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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/akulaku/hosts/akulaku-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akulaku-hosts.yml
- group: build
  href: https://artifacts.apis.io/akulaku/integrations/akulaku-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/akulaku-integration-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.akulaku.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.akulaku.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.akulaku.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.akulaku.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developer.akulaku.com/documentation
- group: operate
  title: ''
  type: Support
  url: https://developer.akulaku.com/faq
- group: auth
  href: https://artifacts.apis.io/akulaku/security/akulaku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akulaku-domain-security.yml
coverage:
  checked: '2026-12-07'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.akulaku.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Akulaku is a Southeast Asian fintech and e-commerce platform serving Indonesia, the Philippines, Vietnam, and Malaysia, combining an online shopping marketplace with buy-now-pay-later (PayLater / Akucicil) installment credit and digital banking services. For merchants and partners it runs the Akulaku Open Platform (developer.akulaku.com), a vendor/seller integration surface exposing e-commerce and fulfillment APIs such as Add Item, Get Order Detail, and Init, alongside a Competence Center API set, a developer Console, and testing accounts to accelerate integration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akulaku.png
layout: provider
modified: '2026-10-06'
name: Akulaku
nav: Providers
network: true
overview: 'Akulaku is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Buy Now Pay Later, E-Commerce, and Payments.


  Akulaku''s developer surface includes engineering blog, documentation, API reference, support, and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 19.5
      score: 0.0
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.42
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akulaku/akulaku-2026-07-25T195536.png
security:
- kind: domain-security
  name: Akulaku Domain Security
  slug: akulaku-domain-security
  summary_line: TLSv1.2 · DMARC
slug: akulaku
tags:
- Company
- Fintech
- Buy Now Pay Later
- E-Commerce
- Payments
- Digital Banking
- Merchant Platform
- Southeast Asia
website: https://www.akulaku.com/
---
