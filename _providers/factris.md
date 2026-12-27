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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.factris.com/en/feed/
- group: auth
  href: https://artifacts.apis.io/factris/security/factris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.factris.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://www.factris.com/en/apply-for-invoice-factoring/
- group: start
  title: ''
  type: Login
  url: https://app.factris.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.factris.com/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.factris.com/en/support-faq/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.factris.com/en/knowledge-base/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.factris.com/en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.factris.com/en/privacy-policy/
- group: other
  href: https://artifacts.apis.io/factris/eligibility/factris-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/factris-eligibility.yml
created: '2026-07-17'
description: Factris is a European fintech that provides invoice financing (factoring) for small and medium-sized enterprises, converting unpaid B2B invoices into working capital within 24 hours. Its services span invoice financing, debtor management and collections, credit insurance, and credit-risk assessment, delivered through the self-service FAB platform where customers upload invoices and track payments. Factris operates across the Netherlands, Lithuania, and other European markets and has financed over two billion euros in receivables. This profile was surfaced as a portfolio company of Speedinvest and is being enriched in the API Evangelist network; Factris publishes no public developer API or documentation at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/factris.png
layout: provider
modified: '2026-10-06'
name: Factris
nav: Providers
network: true
overview: 'Factris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Factoring, Invoice Financing, and Working Capital.


  Factris'' developer surface includes signup flow, engineering blog, support, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/factris/factris-2026-07-25T214144.png
security:
- kind: domain-security
  name: Factris Domain Security
  slug: factris-domain-security
  summary_line: TLSv1.3 · DMARC
slug: factris
tags:
- Company
- Fintech
- Factoring
- Invoice Financing
- Working Capital
- SME Finance
- Debtor Management
- Credit Insurance
- Europe
website: https://www.factris.com/en/
---
