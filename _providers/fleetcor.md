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
- description: Corpay's commercial card portfolio covers the Corpay Mastercard, Corpay World Elite Mastercard, virtual / ghost cards, and supplier-direct payment cards. Integration with ERP and expense systems is de
  name: Corpay Commercial Cards
  slug: commercial-cards
- description: Corpay's AP automation platform covers invoice capture and approval routing, payments automation across virtual card / ACH / check, purchase order automation with PO-to-invoice matching, and pre-built
  name: Corpay AP Automation
  slug: ap-automation
- description: Corpay Cross-Border (formerly Cambridge Global Payments, acquired in 2017 for $690M, and further expanded by the 2025 $2.2B acquisition of Alpha Group International) processes 4.1+ million payments an
  name: Corpay Cross-Border Payments
  slug: cross-border
- description: The original FLEETCOR business line, covering fuel cards, fleet cards, and trucking-focused payments — including the Comdata brand (acquired 2014 for $3.45B) for the over-the-road trucking market. Car
  name: Corpay Fuel & Fleet Cards
  slug: fuel-fleet-cards
- description: Corpay's lodging and corporate travel offering for workforces with project, crew, and contractor lodging needs — booking, management, and consolidated billing. No public developer or API surface.
  name: Corpay Workforce Lodging & Travel
  slug: lodging
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.corpay.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/fleetcor/security/fleetcor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetcor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corpay.com
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.fleetcor.com
- group: company
  title: ''
  type: About
  url: https://www.corpay.com/about
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.corpay.com
- group: other
  title: ''
  type: NYSETicker
  url: https://www.nyse.com/quote/XNYS:CPAY
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corpay
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corpay.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corpay.com/terms-of-use
- group: operate
  title: ''
  type: Contact
  url: https://www.corpay.com/contact
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Corpay
created: '2026-05-22'
description: 'Corpay is a global S&P 500 corporate payments company (NYSE: CPAY) that resulted from the March 2024 rebrand of FLEETCOR Technologies. The company serves more than 800,000 business clients across 200+ countries in 140+ currencies and processed approximately $400 billion in payments in 2024 with reported revenue of about $4.0B. Corpay operates across five product lines built largely through acquisition — Commercial Cards (including Corpay Mastercard), AP Automation (extended by the 2024 acquisition of Paymerang), Cross-Border Payments (built on the 2017 acquisition of Cambridge Global Payments and the 2025 acquisition of Alpha Group International), Fuel & Fleet Cards (the original FLEETCOR business plus the 2014 acquisition of Comdata), and Workforce Lodging & Travel. Despite this scale, Corpay does not operate a public developer portal — there is no developer.corpay.com, no public OpenAPI catalog, no public GitHub presence, and no self-service API key issuance. All integration
  surfaces (ERP connectors for NetSuite, Sage, Microsoft Dynamics, QuickBooks, Acumatica, CMiC, Deltek, Trimble; the former Cambridge cross-border payments API; AP-automation API hooks) are sales-led and gated behind enterprise contracts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fleetcor.png
layout: provider
modified: '2026-10-06'
name: Corpay (formerly FLEETCOR)
nav: Providers
network: true
overview: 'Corpay (formerly FLEETCOR) is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B Payments, Corporate Payments, Fleet Cards, Fuel Cards, and Commercial Cards.


  Corpay (formerly FLEETCOR)''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 19.5
      score: 7.5
      weight: 0.15
    base: 9.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.32
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleetcor/fleetcor-2026-06-20T181309.png
security:
- kind: domain-security
  name: Corpay (formerly FLEETCOR) Domain Security
  slug: fleetcor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fleetcor
tags:
- B2B Payments
- Corporate Payments
- Fleet Cards
- Fuel Cards
- Commercial Cards
- AP Automation
- Accounts Payable
- Cross-Border Payments
- Foreign Exchange
- Lodging
- Expense Management
- ERP Integration
website: https://www.corpay.com
---
