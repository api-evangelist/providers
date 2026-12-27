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
api_count: 5
apis:
- description: PSD2-compliant Account Information Service. Returns account lists, balances, and transaction history for Rabobank payment accounts after the account-holder grants explicit consent. Aligned with the Be
  name: Rabobank Account Information API (PSD2 AIS)
  slug: account-information
- description: PSD2-compliant Payment Initiation Service. Allows licensed PISPs to initiate SEPA Credit Transfers, SEPA Instant Credit Transfers, and cross-border payments from a customer's Rabobank account after St
  name: Rabobank Payment Initiation API (PSD2 PIS)
  slug: payment-initiation
- description: PSD2-compliant Funds Confirmation Service. Card-issuer payment service providers (CBPIIs) can confirm whether a specific amount is available on a Rabobank payment account at the time of a card-based p
  name: Rabobank Funds Confirmation API (PSD2 PIIS / CBPII)
  slug: funds-confirmation
- description: Commercial premium API for corporate cash management - initiating SEPA Credit Transfers and SEPA Instant Credit Transfers on a contracted Rabobank corporate account without per-payment customer SCA, i
  name: Rabobank Premium Payments / SEPA Credit Transfer API
  slug: premium-payments
- description: Real-time event-notification API delivering payment, account, and consent state changes to a registered callback or webhook endpoint for integrated corporate and TPP applications.
  name: Rabobank Notifications API
  slug: notifications
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/rabobank/hosts/rabobank-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rabobank-hosts.yml
- group: build
  href: https://artifacts.apis.io/rabobank/integrations/rabobank-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rabobank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rabobank/vendors/rabobank-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rabobank-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rabobank/security/rabobank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rabobank-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rabobank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rabobank
- group: company
  title: ''
  type: Website
  url: https://www.rabobank.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.developer.rabobank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developer.rabobank.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developer.rabobank.com/
- group: start
  title: ''
  type: LegacyDeveloperPortal
  url: https://developer.rabobank.nl/
coverage:
  checked: '2026-12-19'
  detail: Access to OpenAPI specifications is blocked by 403 Forbidden, requiring authentication.
  evidence:
  - status: 403
    url: https://api.rabobank.nl/openapi/sandbox/payments/account-information/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-05'
description: Rabobank is a Dutch multinational banking and financial services company organized as a cooperative with a strong focus on the food and agriculture sector. It serves retail, business, corporate, and wholesale customers in the Netherlands and operates a global Food & Agribusiness practice through Rabobank Wholesale & Rural and the Rabobank Group internationally. Rabobank publishes a developer portal at docs.developer.rabobank.com (legacy URL developer.rabobank.nl redirects there) exposing PSD2-mandated open banking APIs (Account Information, Payment Initiation, Funds Confirmation) as well as Premium / Beyond-PSD2 commercial APIs for corporate cash management and notifications, with sandbox endpoints for development and a regulated production tier under PSD2 Strong Customer Authentication. Underlying schemes are aligned with the Berlin Group NextGenPSD2 XS2A Framework.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rabobank.png
layout: provider
modified: '2026-05-09'
name: Rabobank
nav: Providers
network: true
overview: 'Rabobank is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Banks, Banking, Open Banking, and PSD2.


  Rabobank''s developer surface includes documentation, API reference, and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 12.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rabobank/rabobank-2026-06-20T192506.png
security:
- kind: domain-security
  name: Rabobank Domain Security
  slug: rabobank-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rabobank
tags:
- Finance
- Banks
- Banking
- Open Banking
- PSD2
- Berlin Group
- Agriculture
- Cooperative
- European Banking
- Netherlands
website: https://www.rabobank.com/
---
