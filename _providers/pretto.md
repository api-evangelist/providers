---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/pretto/security/pretto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pretto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pretto.fr/
- group: company
  title: ''
  type: About
  url: https://www.pretto.fr/notre-service/
- group: operate
  title: ''
  type: Support
  url: https://www.pretto.fr/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.pretto.fr/fr
- group: company
  title: ''
  type: Blog
  url: https://www.pretto.fr/actualites/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finspot
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pretto.fr/courtier-credit/courtier-immobilier-comment-ca-marche/prix-courtier/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pretto.fr/cgu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pretto.fr/privacy/
- group: commercial
  title: ''
  type: LegalNotices
  url: https://www.pretto.fr/mentions-legales/
- group: company
  title: ''
  type: Careers
  url: https://www.pretto.fr/nous-rejoindre/
- group: company
  title: ''
  type: Partners
  url: https://www.prettogalaxie.fr/
- group: build
  href: https://artifacts.apis.io/pretto/packages/pretto-packages.yml
  title: ''
  type: Packages
  url: packages/pretto-packages.yml
- group: agent
  href: https://artifacts.apis.io/pretto/llms/pretto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pretto-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pretto/plans/pretto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pretto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pretto/rate-limits/pretto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pretto-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pretto/conformance/pretto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pretto-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.pretto.fr/mentions-legales/
- group: commercial
  href: https://artifacts.apis.io/pretto/terms/pretto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pretto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pretto/privacy/pretto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pretto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pretto/eligibility/pretto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pretto-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pretto/data-license/pretto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pretto-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: Pretto's API reference route exists at https://api.pretto.fr/api-docs but is protected by HTTP Basic auth (401), and the developers.pretto.fr ReadMe hub 302s to /inactive and then 401s — while sibling paths on the same API host return 404, so the gate is real and the contract is issued only to Pretto Galaxie broker partners under agreement, never published.
  evidence:
  - status: 401
    url: https://api.pretto.fr/api-docs
  - status: 404
    url: https://api.pretto.fr/api-docsX
  - status: 302
    url: https://developers.pretto.fr/
  - status: 401
    url: https://developers.pretto.fr/inactive
  - status: 404
    url: https://api.pretto.fr/openapi.json
  - status: 404
    url: https://www.pretto.fr/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-08-17'
description: 'Pretto is a French online mortgage brokerage (courtier en credit immobilier) operated by FINSPOT SAS, founded in 2016 and headquartered in Paris. It runs a digital platform that lets borrowers simulate a home loan, compare rates across more than 125 partner banks, assemble a financing file and be accompanied by a human credit expert through to signature, and it publishes a transparent, non-negotiable fee schedule instead of the bank-funded commission model used by most French brokers. Pretto also operates Pretto Galaxie, a B2B network that opens the same technology stack — semi-automated file assembly, an embeddable loan simulator, a client portal, a commission dashboard and a back-office service — to independent brokers, and Pretto Search, a consumer property-search product priced against real borrowing capacity. FINSPOT is registered with ORIAS (17000916) as a banking/payment-services and insurance broker and is supervised by the ACPR. As of this pass Pretto publishes no
  public developer program: the api.pretto.fr host serves its API reference behind HTTP Basic auth and the developers.pretto.fr ReadMe hub is deactivated.'
image: https://res.cloudinary.com/pretto-fr/image/upload/c_fill,w_1200,h_630,f_auto,q_auto/website/pretto-og-default
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.production.pretto.fr over HTTP; 5 tools listed.
  name: Pretto MCP Server
  slug: pretto
modified: '2026-08-17'
name: Pretto
nav: Providers
network: true
overview: 'Pretto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech Insurtech, Mortgage, Lending, and Real Estate.


  Pretto''s developer surface includes support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Pretto Plans Pricing
  plan_count: 0
  slug: pretto-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Pretto Rate Limits
  slug: pretto-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 16.6
      score: 19.0
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 17.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pretto/pretto-2026-09-02T151949.png
security:
- kind: domain-security
  name: Pretto Domain Security
  slug: pretto-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pretto
tags:
- Company
- Fintech Insurtech
- Mortgage
- Lending
- Real Estate
- Brokerage
- France
- Consumer Finance
- Financial Services
website: https://www.pretto.fr/
---
