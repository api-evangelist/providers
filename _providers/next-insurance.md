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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Conceptual GraphQL schema for the ERGO NEXT Insurance (formerly NEXT Insurance) NEXT Connect embedded insurance platform.
  name: ERGO NEXT Insurance GraphQL
  slug: graphql
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/next-insurance/security/next-insurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/next-insurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nextinsurance.com
- group: company
  title: ''
  type: PartnerProgram
  url: https://www.nextinsurance.com/become-a-partner/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.nextinsurance.com/help-center/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nextinsurance.com/newsroom/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.nextinsurance.com/newsroom/press-releases/
- group: company
  title: ''
  type: PressKit
  url: https://www.nextinsurance.com/newsroom/press-kit/
- group: company
  title: ''
  type: Blog
  url: https://www.nextinsurance.com/blog/
- group: other
  title: ''
  type: NextConnect
  url: https://www.nextinsurance.com/blog/announcing-next-connect/
- group: other
  title: ''
  type: Rebrand
  url: https://www.nextinsurance.com/blog/next-insurance-rebrands-as-ergo-next-insurance/
- group: other
  title: ''
  type: Acquisition
  url: https://www.nextinsurance.com/blog/ergo-successfully-finalizes-the-full-acquisition-of-next-insurance/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.ergo.com
- group: company
  title: ''
  type: Careers
  url: https://www.nextinsurance.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.nextinsurance.com/help-center/
- group: company
  title: ''
  type: PressEmail
  url: mailto:pr@nextinsurance.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/next-insurance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/next-insurance/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/nextinsurance
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/nextinsurance/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@nextinsurance
- group: build
  title: ''
  type: PartnerIntegration
  url: https://docs.checkhq.com/docs/check-next-component-integration-guide
- group: build
  title: ''
  type: PartnerIntegration
  url: https://embedded.gusto.com/blog/next-insurance-workers-comp-via-gusto-embedded-payroll/
created: '2026-05-25'
description: ERGO NEXT Insurance (formerly NEXT Insurance) is a Palo Alto, California technology-first Property & Casualty insurer focused on the specific needs of U.S. small and medium-sized business owners. Founded in 2016, the company offers fully digital commercial coverage including General Liability, Workers' Compensation, Business Owner's Policy (BOP), Professional Liability / Errors & Omissions, Commercial Property, Commercial Auto, Tools & Equipment, Employment Practices Liability, Product Liability, and Liquor Liability — serving more than 750,000 customers across 1,300+ professions. In March 2025 Munich Re signed a definitive agreement to acquire 100% of NEXT Insurance at a valuation of $2.6 billion; ERGO Group AG (Munich Re's primary insurance arm) closed the full acquisition on July 1, 2025 and on January 15, 2026 the company rebranded as ERGO NEXT Insurance, becoming Munich Re/ERGO's foothold in the U.S. SMB market. ERGO NEXT's partner-facing surface is NEXT Connect, an embedded
  insurance platform that lets payroll, point-of-sale, accounting, e-commerce, payments, banking, and fintech platforms quote and bind small-business coverage from within their own product through low-code components and API calls. NEXT Connect aggregates 15+ carriers (including ERGO NEXT itself, Travelers, Liberty Mutual, Chubb, CNA, The Hartford) and is documented in the wild through embedded-payroll partners such as Check, Gusto Embedded, Intuit QuickBooks, Square, LegalZoom, and Amazon Business Prime, but ERGO NEXT does not publish a public developer portal, OpenAPI specification, or self-serve SDKs — partner onboarding is gated through a partnerships team. The company also offers a pay-as-you-go Workers' Comp product that integrates with partner payroll runs so premium is calculated against actual per-cycle W-2 wages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/next-insurance.png
layout: provider
modified: '2026-05-25'
name: ERGO NEXT Insurance
nav: Providers
network: true
overview: 'ERGO NEXT Insurance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Property and Casualty, Commercial Insurance, Small Business, and Embedded Insurance.


  ERGO NEXT Insurance''s developer surface includes engineering blog, GitHub presence, YouTube channel, and 19 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 16.6
      score: 0.0
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/next-insurance/next-insurance-2026-08-07T185159.png
security:
- kind: domain-security
  name: ERGO NEXT Insurance Domain Security
  slug: next-insurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: next-insurance
tags:
- Insurance
- Property and Casualty
- Commercial Insurance
- Small Business
- Embedded Insurance
- Workers Compensation
- General Liability
- Business Owners Policy
- Professional Liability
- Commercial Property
- Commercial Auto
- Underwriting
- Pay-as-you-go
- Munich Re
- ERGO
website: https://www.nextinsurance.com
---
