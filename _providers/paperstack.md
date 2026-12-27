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
- group: auth
  href: https://artifacts.apis.io/paperstack/security/paperstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paperstack.ai/
- group: company
  title: ''
  type: About
  url: https://www.paperstack.ai/about-paperstack
- group: company
  title: ''
  type: Blog
  url: https://www.paperstack.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://paperstack.typeform.com/onboarding
- group: operate
  title: ''
  type: Support
  url: mailto:support@paperstack.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paperstack.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paperstack.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getpaperstack
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/paperstack
- group: other
  href: https://artifacts.apis.io/paperstack/privacy/paperstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paperstack-privacy-policy.yml
created: '2026-07-17'
description: Paperstack is a Canadian fintech operating a private-credit / working-capital financing platform for direct-to-consumer (DTC), e-commerce, and retail consumer brands. It provides non-dilutive, revenue-based funding of up to $5,000,000 that brands can use without restrictions to purchase inventory, invest in advertising, and finance payroll, with transparent flat fees (typically 4-10%) and no origination or late fees. Paperstack couples a network of lending partners with proprietary AI/ML underwriting software that integrates directly into a brand's financial and e-commerce data to assess creditworthiness and project future performance in real time. Founded by Assel Beglinova (CEO) and Vadim Lidich (CTO) and backed by Techstars, the company has processed over 1,500 funding applications. As of this enrichment pass Paperstack publishes a customer-facing product and marketing site only; it exposes no public developer API, SDKs, or developer documentation.
image: https://cdn.prod.website-files.com/64cbb2aa171a82aed9aef455/64cbb485918c3487dac10823_paperstack-logo-transparent.webp
layout: provider
modified: '2026-07-20'
name: Paperstack
nav: Providers
network: true
overview: 'Paperstack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Working Capital.


  Paperstack''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paperstack/paperstack-2026-08-07T191346.png
security:
- kind: domain-security
  name: Paperstack Domain Security
  slug: paperstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paperstack
tags:
- Company
- Financial Services
- Fintech
- Lending
- Working Capital
- Revenue-Based Financing
- Private Credit
- E-Commerce
- Direct to Consumer
- Canada
website: https://www.paperstack.ai/
---
