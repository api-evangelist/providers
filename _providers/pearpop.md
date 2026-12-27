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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/pearpop/security/pearpop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pearpop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pearpop.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pearpop.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pearpop.ai/privacy
- group: other
  title: ''
  type: SignIn
  url: https://pearpop.ai/signin
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pearpop
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/pearpop/
- group: company
  title: ''
  type: Investors
  url: https://forgeglobal.com/pearpop_stock/
- group: commercial
  href: https://artifacts.apis.io/pearpop/terms/pearpop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pearpop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pearpop/privacy/pearpop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pearpop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pearpop/eligibility/pearpop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pearpop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pearpop/ai-preferences/pearpop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pearpop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pearpop/data-license/pearpop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pearpop-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: Pearpop ships no developer surface at all — pearpop.com is a 15-page Framer marketing site whose sitemap contains no docs or developer page, api.pearpop.com is a dangling CNAME to a deleted AWS API Gateway custom domain, and the only live API namespace (pearpop.ai/api/*) 302s every anonymous call to the Pearpop.AI sign-in page.
  evidence:
  - status: 404
    url: https://www.pearpop.com/developers
  - status: 404
    url: https://www.pearpop.com/openapi.json
  - status: 200
    url: https://www.pearpop.com/sitemap.xml
  - status: 302
    url: https://pearpop.ai/api/health
  - status: 404
    url: https://pearpop.ai/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: Pearpop, Inc. is a Los Angeles-based creator marketing company founded in October 2020 by Cole Mason and Guy Oseary. It began as a two-sided social collaboration marketplace where brands could book social-media creators on demand under a performance-based, pay-per-placement model, and has since grown into a full-service creator marketing partner running campaigns for brands including Netflix, Microsoft, Chipotle, Klarna and Activision. Its current product line is marketed at pearpop.com (brand campaigns, creator representation and events) plus Pearpop.AI at pearpop.ai — described in Pearpop's own terms of service as an AI-powered email platform for content creators and influencers that handles brand-deal inboxes, contract review, rate recommendations and payments. Pearpop publishes no public developer program, API documentation, SDKs or machine-readable API specification; the only live API namespace, pearpop.ai/api/*, redirects unauthenticated callers to the application sign-in
  page.
image: https://framerusercontent.com/assets/ao2KsbBYtXXhJYI7gchP67vlJaI.png
layout: provider
modified: '2026-08-04'
name: PearPop
nav: Providers
network: true
overview: PearPop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Economy, Influencer Marketing, Social Media, and Marketing.
random_paper: 39
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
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
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pearpop/pearpop-2026-09-02T150937.png
security:
- kind: domain-security
  name: PearPop Domain Security
  slug: pearpop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pearpop
tags:
- Company
- Creator Economy
- Influencer Marketing
- Social Media
- Marketing
- Marketplace
- Talent Management
- Artificial Intelligence
website: https://www.pearpop.com/
---
