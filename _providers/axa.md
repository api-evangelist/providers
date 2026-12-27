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
artifact_total: 11
common:
- group: company
  title: ''
  type: Blog
  url: https://www.axa.com/en/news
- group: auth
  href: https://artifacts.apis.io/axa/security/axa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axa-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/axa-group
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/axa
- group: company
  title: ''
  type: Website
  url: https://www.axa.com/
- group: other
  title: ''
  type: GroupSite
  url: https://group.axa.com/
- group: company
  title: ''
  type: Partners
  url: https://www.axapartners.com/
- group: other
  title: ''
  type: AXAXL
  url: https://axaxl.com/
- group: other
  title: ''
  type: Brokers
  url: https://axaxl.com/brokers
- group: other
  title: ''
  type: Suppliers
  url: https://www.axa.com/en/about-us/suppliers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.axa.com/en/page/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.axa.com/en/page/general-terms-and-conditions-of-use
- group: operate
  title: ''
  type: Contact
  url: https://www.axa.com/en/about-us/contact
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  href: https://artifacts.apis.io/axa/privacy/axa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axa-privacy-policy.yml
created: '2026-05-05'
description: AXA is a French multinational insurance firm and one of the world's largest providers of life, health, property & casualty, and asset management services. AXA does not publish a single global developer portal; technology integration is delivered through country-specific broker and partner portals, AXA Partners B2B2C distribution channels, AXA XL specialty insurance APIs for commercial brokers, and ACORD / EDI standards used across the insurance industry.
features:
- description: AXA operating entities publish country-specific broker and agent portals (e.g. AXA UK, AXA France, AXA Germany) used for quote, bind, and policy servicing.
  name: Country Broker Portals
- description: AXA Partners offers travel, assistance, and embedded insurance distributed via B2B2C partners through private API integrations.
  name: AXA Partners Embedded Insurance
- description: AXA XL provides commercial property, casualty, marine, and specialty risk capacity through ACORD-aligned broker workflows.
  name: AXA XL Specialty Insurance
- description: Policy, claims, and accounting transactions are exchanged with brokers and reinsurers using ACORD AL3 and ACORD XML standards.
  name: ACORD Messaging
- description: Investor relations, ESG disclosures, and group press releases are published on group.axa.com.
  name: Group Communications
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axa.png
layout: provider
modified: '2026-10-06'
name: AXA
nav: Providers
network: true
overview: 'AXA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Financial Services, and Asset Management.


  AXA''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.92
      facet: regulatory
      mean: 16.6
      score: 10.5
      weight: 0.15
    base: 8.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axa/axa-2026-06-20T172806.png
security:
- kind: domain-security
  name: AXA Domain Security
  slug: axa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: axa
tags:
- Insurance
- Financial Services
- Asset Management
use_cases:
- description: Brokers issue quotes, bind policies, and service customers through AXA's country-specific portals and ACORD-aligned channels.
  name: Broker Policy Administration
- description: Banks, telcos, and travel platforms distribute AXA-branded coverage through AXA Partners B2B2C agreements.
  name: Embedded Insurance Distribution
- description: First notice of loss and claims status updates are exchanged with policyholders, brokers, and repair networks.
  name: Claims Notification and Servicing
- description: Treaty and facultative placements with reinsurers use ACORD reinsurance accounting and claims messaging.
  name: Reinsurance and Capacity Placement
- description: AXA publishes climate, biodiversity, and sustainability disclosures aligned with TCFD, CSRD, and SBTi frameworks.
  name: ESG and Sustainability Reporting
website: https://www.axa.com/
---
