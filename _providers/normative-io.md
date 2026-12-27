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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/normative-io/security/normative-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/normative-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/normative-io/security/normative-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/normative-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/normative-io/security/normative-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/normative-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://normative.io
- group: other
  title: ''
  type: Platform
  url: https://normative.io/platform
- group: other
  title: ''
  type: CarbonAccounting
  url: https://normative.io/platform/carbon-accounting
- group: other
  title: ''
  type: ProductCarbonFootprint
  url: https://normative.io/platform/product-carbon-footprint
- group: other
  title: ''
  type: SupplyChainEngagement
  url: https://normative.io/platform/supply-chain-engagement
- group: other
  title: ''
  type: CarbonExpertise
  url: https://normative.io/platform/carbon-expertise
- group: other
  title: ''
  type: SBTi
  url: https://normative.io/platform/sbti
- group: other
  title: ''
  type: CSRD
  url: https://normative.io/platform/csrd-solution
- group: other
  title: ''
  type: CBAM
  url: https://normative.io/platform/cbam-reporting
- group: commercial
  title: ''
  type: Pricing
  url: https://normative.io/pricing
- group: other
  title: ''
  type: Customers
  url: https://normative.io/customers
- group: other
  title: ''
  type: Resources
  url: https://normative.io/resources
- group: company
  title: ''
  type: Blog
  url: https://normative.io/blog
- group: company
  title: ''
  type: About
  url: https://normative.io/about
- group: company
  title: ''
  type: Careers
  url: https://normative.io/careers
- group: operate
  title: ''
  type: Contact
  url: https://normative.io/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/normative-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/normative-io
created: '2026-05-24'
description: Normative is a Stockholm, Sweden-based carbon accounting and ESG reporting software company helping enterprises measure, report, and reduce their greenhouse gas emissions across scopes 1, 2, and 3. Its platform combines a library of more than 349,000 region- and sector-specific emission factors with workflows for product carbon footprint (PCF), supply chain engagement, Science Based Targets initiative (SBTi) target setting, Corporate Sustainability Reporting Directive (CSRD) disclosure, and Carbon Border Adjustment Mechanism (CBAM) reporting. Calculations are built to the GHG Protocol and independently verified by TÜV SÜD against ISO/IEC 25051. Customers include Vodafone, Hertz, Hitachi Rail, and Flying Tiger Copenhagen, and every account is paired with a named, GHG Protocol-certified Climate Strategy Advisor rather than a traditional support helpdesk. The company's revenue model is enterprise SaaS subscriptions plus advisory services; Normative does not publish a public developer
  API, SDK, or open-source release, and its GitHub organization (normative-io) currently exposes no public repositories.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/normative-io.png
layout: provider
modified: '2026-05-24'
name: Normative
nav: Providers
network: true
overview: 'Normative is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Accounting, ESG Reporting, Sustainability, CSRD, and CBAM.


  Normative''s developer surface includes pricing, engineering blog, GitHub presence, and 18 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 9.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/normative-io/normative-io-2026-06-20T190412.png
security:
- kind: domain-security
  name: Normative Domain Security
  slug: normative-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Normative Vulnerability Disclosure
  slug: normative-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Normative Trust Center
  slug: normative-io-trust-center
  summary_line: ISO 27001
slug: normative-io
tags:
- Carbon Accounting
- ESG Reporting
- Sustainability
- CSRD
- CBAM
- SBTi
- GHG Protocol
- Scope 3 Emissions
- Product Carbon Footprint
- Supply Chain
- Climate Tech
- Net Zero
- Enterprise Saas
website: https://normative.io
---
