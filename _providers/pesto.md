---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/pesto/hosts/pesto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pesto-hosts.yml
- group: build
  href: https://artifacts.apis.io/pesto/integrations/pesto-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pesto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pesto/vendors/pesto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pesto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pesto/security/pesto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pesto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getpesto.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpesto.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://files.getpesto.com/legal/Pesto-Terms-of-Service.pdf
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getpesto.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://getpesto.com/contact/b2b
coverage:
  checked: '2026-12-23'
  detail: Pesto says it offers "robust APIs" to card-program partners, but it publishes no developer docs or API reference, and every solution page sends you to a "Get a Demo" form at getpesto.com/contact/b2b, while the GraphQL and MCP paths on files.getpesto.com answer 401 to anonymous requests.
  evidence:
  - status: 200
    url: https://getpesto.com/
  - status: 200
    url: https://getpesto.com/contact/b2b
  - status: 401
    url: https://files.getpesto.com/graphql
  - status: 404
    url: https://getpesto.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Pesto (PingLend, Inc., doing business as Pesto) is a San Francisco company that launched the first asset-backed credit card and now provides the infrastructure for banks, credit unions, lenders, brokerages and brands to launch their own revolving, collateral-secured credit card programs, powered by Mastercard. Its platform covers HELOC-backed, share-secured, auto-secured, portfolio-backed and inventory-backed cards, a collateral ledger, underwriting, KYC, card issuance and fulfillment, mobile app and wallet, statementing, collections, fraud monitoring and compliance. The site mentions APIs, but no public developer documentation or API reference is published; access is through a sales demo.
image: https://getpesto.com/seoImage.png
layout: provider
modified: '2026-12-23'
name: Pesto
nav: Providers
network: true
overview: Pesto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit Cards, Secured Credit, Card Issuing, and Fintech.
plans:
- name: Pesto Plans Pricing
  plan_count: 0
  slug: pesto-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Pesto Rate Limits
  slug: pesto-rate-limits
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 19.5
      score: 13.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pesto Domain Security
  slug: pesto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pesto
tags:
- Company
- Credit Cards
- Secured Credit
- Card Issuing
- Fintech
- Lending
- Collateral
website: https://getpesto.com/
---
