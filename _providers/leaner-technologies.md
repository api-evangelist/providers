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
  type: Blog
  url: https://leaner.co.jp/blog/
- group: company
  title: ''
  type: Website
  url: https://leaner.co.jp/
- group: company
  title: ''
  type: ProductWebsite
  url: https://leaner.jp/
- group: company
  title: ''
  type: Blog
  url: https://developer.leaner.co.jp/
- group: company
  title: ''
  type: News
  url: https://leaner.co.jp/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leaner-co-jp
- group: commercial
  title: ''
  type: Pricing
  url: https://leaner.jp/purchasing/price
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leaner.co.jp/privacypolicy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://leaner.co.jp/securitypolicy
- group: auth
  title: ''
  type: Compliance
  url: https://leaner.co.jp/securitypolicy
- group: operate
  title: ''
  type: Contact
  url: https://leaner.co.jp/contact
- group: company
  title: ''
  type: Careers
  url: https://careers.leaner.co.jp/engineering
- group: design
  href: https://artifacts.apis.io/leaner-technologies/conformance/leaner-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leaner-technologies-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leaner-technologies/well-known/leaner-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leaner-technologies-well-known.yml
- group: agent
  href: https://artifacts.apis.io/leaner-technologies/llms/leaner-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaner-technologies-llms.txt
- group: auth
  href: https://artifacts.apis.io/leaner-technologies/security/leaner-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaner-technologies-domain-security.yml
- group: other
  href: https://artifacts.apis.io/leaner-technologies/privacy/leaner-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leaner-technologies-privacy-policy.yml
created: '2026-07-17'
description: 'Leaner Technologies (株式会社Leaner Technologies) is a Tokyo-based B2B SaaS company founded on February 22, 2019 by CEO Yusuke Ohira, operating under the mission "調達のスタンダードを刷新し続ける" (continuously renew the standard of procurement). It builds the "Leaner" (リーナー) cloud suite for corporate procurement and purchasing departments: Leaner購買 (purchasing), a purchase-to-pay system covering quotation, approval workflow, ordering, receiving and payment; Leaner sourcing, a quotation and sourcing workspace; Leaner Connect, an SRM supplier-relationship platform; plus procurement BPO and consulting services. The platform aggregates supplier and EC catalogs (including Amazon Business and MonotaRO) into cross-catalog search, and applies AI to classify purchasing data for indirect-spend visibility and cost optimization. The company holds ISMS ISO/IEC 27001:2013 / JIS Q 27001:2014 certification (registration JP21/080659, February 2021). Leaner publishes no public developer portal, API reference,
  or client SDKs as of this enrichment pass — its integration surface is delivered through partner catalog connections rather than a self-serve API program.'
image: https://storage.googleapis.com/production-os-assets/assets/c11c0616-012a-49ba-82d9-ec3569159ba3
layout: provider
modified: '2026-10-06'
name: Leaner Technologies
nav: Providers
network: true
overview: 'Leaner Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Procurement, Purchasing, and Spend Management.


  Leaner Technologies'' developer surface includes engineering blog, product news, pricing, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 14.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 14.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leaner-technologies/leaner-technologies-2026-07-25T224738.png
security:
- kind: domain-security
  name: Leaner Technologies Domain Security
  slug: leaner-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leaner-technologies
tags:
- Company
- Cloud
- Procurement
- Purchasing
- Spend Management
- Sourcing
- Supplier Relationship Management
- Enterprise Saas
- Japan
- Indirect Spend
website: https://leaner.co.jp/
---
