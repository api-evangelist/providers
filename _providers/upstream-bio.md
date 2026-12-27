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
  href: https://artifacts.apis.io/upstream-bio/security/upstream-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upstream-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upstreambio.com/
- group: company
  title: ''
  type: About
  url: https://upstreambio.com/about/
- group: company
  title: ''
  type: Blog
  url: https://investors.upstreambio.com/news-events/news-releases
- group: company
  title: ''
  type: BlogRSS
  url: https://upstreambio.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://investors.upstreambio.com/shareholder-services/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upstreambio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upstreambio.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upstreambio
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.upstreambio.com/
- group: agent
  href: https://artifacts.apis.io/upstream-bio/llms/upstream-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upstream-bio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/upstream-bio/terms/upstream-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upstream-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upstream-bio/privacy/upstream-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upstream-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upstream-bio/eligibility/upstream-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upstream-bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/upstream-bio/data-license/upstream-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upstream-bio-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: Upstream Bio is a Nasdaq-listed clinical-stage drug developer whose product is a single therapeutic program (verekitug, an anti-TSLP-receptor antibody in Phase 2/3); upstreambio.com is a fourteen-page WordPress marketing site with no /developers, /docs or /api path at all, the investor material lives on a hosted IR subdomain, and the only machine-readable endpoints on either host are the CMS defaults — an RSS feed, a Yoast sitemap, and WordPress core's undocumented, noindexed /wp-json/ route index — rather than any published product API.
  evidence:
  - status: 200
    url: https://upstreambio.com/
  - status: 404
    url: https://upstreambio.com/openapi.json
  - status: 404
    url: https://upstreambio.com/swagger.json
  - status: 404
    url: https://upstreambio.com/graphql
  - status: 404
    url: https://upstreambio.com/llms.txt
  - status: 404
    url: https://upstreambio.com/.well-known/api-catalog
  - status: 404
    url: https://upstreambio.com/.well-known/agent-card.json
  - status: 404
    url: https://upstreambio.com/.well-known/agent.json
  - status: 404
    url: https://investors.upstreambio.com/llms.txt
  - status: 404
    url: https://investors.upstreambio.com/.well-known/api-catalog
  - status: 200
    url: https://upstreambio.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-09-02'
description: 'Upstream Bio is a clinical-stage biotechnology company headquartered at 460 Totten Pond Road in Waltham, Massachusetts, founded in 2021 and listed on Nasdaq as UPB since its October 2024 IPO. The company develops treatments for inflammatory disease with an initial focus on severe respiratory disorders, and its strategy is built around a single lead asset: verekitug (UPB-101), described by the company as the only known antagonist in clinical development that targets the receptor for thymic stromal lymphopoietin (TSLP). Verekitug has been advanced into Phase 2 studies in severe asthma, chronic rhinosinusitis with nasal polyps (CRSwNP) and chronic obstructive pulmonary disease (COPD), with a Phase 3 development strategy announced in 2026. Upstream Bio is a therapeutics developer rather than a software vendor: upstreambio.com is a fourteen-page WordPress marketing site, investor material is served from a hosted Q4-style investor-relations subdomain, and the company publishes no
  developer program, no public API, no SDK and no machine-readable API contract.'
image: https://upstreambio.com/wp-content/uploads/2026/08/upstream-bio-social-image.jpg
layout: provider
modified: '2026-09-02'
name: Upstream Bio
nav: Providers
network: true
overview: 'Upstream Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Healthcare.


  Upstream Bio''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upstream-bio/upstream-bio-2026-10-11T131517.png
security:
- kind: domain-security
  name: Upstream Bio Domain Security
  slug: upstream-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: upstream-bio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Healthcare
- Immunology
- Respiratory
- Clinical Trials
- Drug Development
- NASDAQ
website: https://upstreambio.com/
---
