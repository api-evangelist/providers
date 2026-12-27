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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.axitrust.com/blog-feed.xml
- group: auth
  href: https://artifacts.apis.io/axitrust/security/axitrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axitrust-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/axitrust/llms/axitrust-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axitrust-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.axitrust.com
- group: company
  title: ''
  type: About
  url: https://www.axitrust.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.axitrust.com/blogs
- group: operate
  title: Knowledge Hub
  type: Support
  url: https://www.axitrust.com/knowledge-hub
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.axitrust.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.axitrust.com/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/AxiTrust
- group: commercial
  href: https://artifacts.apis.io/axitrust/terms/axitrust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/axitrust-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/axitrust/privacy/axitrust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/axitrust-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/axitrust/eligibility/axitrust-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/axitrust-eligibility.yml
created: '2026-07-17'
description: axiTrust is a technology and consulting platform for the Indian surety-bond market, connecting IRDAI-licensed insurers, MSMEs, and government procurement bodies. Its platform unifies application processing, underwriting checks, and insurance surety bond issuance, with dashboards for tracking bonds, partners, and claims, plus integrations to financial, legal, banking, and ROC data sources. axiTrust also offers consulting services including discovery workshops, economic analysis comparing sureties to bank guarantees, and adoption support for enterprises and government departments. It is not an insurer or broker; all insurance surety bonds are issued by IRDAI-licensed insurance companies. axiTrust is a fintech backed by General Catalyst.
image: https://static.wixstatic.com/media/01c8f6_2fc6a0be1f9d4705811a2c9fda00ebc1~mv2.png
layout: provider
modified: '2026-10-06'
name: axiTrust
nav: Providers
network: true
overview: 'axiTrust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Insurtech, and Surety.


  axiTrust''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axitrust/axitrust-2026-07-25T202058.png
security:
- kind: domain-security
  name: axiTrust Domain Security
  slug: axitrust-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: axitrust
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Surety
- MSME
- India
- Government Procurement
website: https://www.axitrust.com
---
