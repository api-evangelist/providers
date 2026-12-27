---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Paperid provides invoicing and payment APIs as described on their pricing page.
  name: Paperid API
  slug: paperid-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/paperid/plans/paperid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paperid-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/paperid/well-known/paperid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paperid-well-known.yml
- group: other
  href: https://artifacts.apis.io/paperid/hosts/paperid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paperid-hosts.yml
- group: other
  href: https://artifacts.apis.io/paperid/vendors/paperid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paperid-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paper.id/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.paper.id/hc/id
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paper.id/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paper.id/pricing
- group: start
  title: ''
  type: Login
  url: https://www.paper.id/webappv1/login
- group: company
  title: ''
  type: Blog
  url: https://www.paper.id/blog/
- group: auth
  href: https://artifacts.apis.io/paperid/security/paperid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paper.id
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite probing API host and docs pages.
  evidence:
  - status: 403
    url: https://api.paper.id/openapi.json
  - status: 403
    url: https://api.paper.id/openapi.yaml
  - status: 403
    url: https://api.paper.id/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Paperid provides a digital platform for managing invoices and business payments in Indonesia. It enables businesses to create, send, and receive invoices, process credit card payments, and apply electronic stamps (e-Meterai) for legal compliance. The service offers automated reminders, payment tracking, and integration with local banks and payment gateways, aiming to simplify cash flow management for SMEs and larger enterprises alike.
image: https://www.paper.id/assets/images/seo/og-paper.webp
layout: provider
modified: '2026-12-18'
name: Paperid
nav: Providers
network: true
overview: 'Paperid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Invoicing, Fintech, and Indonesia.


  Paperid''s developer surface includes support, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Paperid Plans Pricing
  plan_count: 3
  slug: paperid-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 19.5
      score: 15.9
      weight: 0.15
    base: 19.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Paperid Domain Security
  slug: paperid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paperid
tags:
- Company
- Payments
- Invoicing
- Fintech
- Indonesia
website: https://www.paper.id
---
