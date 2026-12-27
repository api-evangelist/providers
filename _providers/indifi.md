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
- group: company
  title: ''
  type: Website
  url: https://www.indifi.com
- group: company
  title: ''
  type: Blog
  url: https://www.indifi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.indifi.com/business-loan/interest-rate
- group: start
  title: ''
  type: SignUp
  url: https://app.indifi.com
- group: operate
  title: ''
  type: Support
  url: https://www.indifi.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.indifi.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.indifi.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/indifi
- group: agent
  href: https://artifacts.apis.io/indifi/llms/indifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indifi-llms.txt
- group: auth
  href: https://artifacts.apis.io/indifi/security/indifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indifi-domain-security.yml
- group: other
  href: https://artifacts.apis.io/indifi/privacy/indifi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/indifi-privacy-policy.yml
created: '2026-07-17'
description: Indifi Technologies Pvt. Ltd. is an Indian digital lending platform that provides collateral-free business loans to micro, small, and medium enterprises (MSMEs). Founded in Gurugram, Indifi originates and underwrites term loans, working-capital lines of credit, unsecured lines of credit, invoice discounting, and merchant cash advances (against POS transaction history), funding them through a network of 15+ RBI-regulated NBFCs and banks as well as its own NBFC, Indifi Capital Pvt. Ltd. (RBI Cert. No. B-14.03389). Loans range up to INR 50 lakhs with tenures up to 36 months and rates from 1.5% per month, assessed largely on business cash-flow, GST, and platform transaction data rather than traditional collateral. Indifi works through industry partnerships with e-commerce marketplaces and sector aggregators and through co-lending/DSA lending partners; it does not currently publish a public developer API or portal. Backed by Accel.
image: https://media.indifi.com/images/website/img/1920x1080/01.webp
layout: provider
modified: '2026-07-19'
name: Indifi
nav: Providers
network: true
overview: 'Indifi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, MSME, and Small Business.


  Indifi''s developer surface includes engineering blog, pricing, signup flow, support, and 7 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/indifi/indifi-2026-07-25T222318.png
security:
- kind: domain-security
  name: Indifi Domain Security
  slug: indifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: indifi
tags:
- Company
- Fintech
- Lending
- MSME
- Small Business
- Business Loans
- Digital Lending
- India
- Invoice Discounting
- Working Capital
website: https://www.indifi.com
---
