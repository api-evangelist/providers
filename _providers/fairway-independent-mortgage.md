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
api_count: 1
apis:
- description: Apply for a Home Loan Online API documented on Fairway website. Provides endpoints for loan applications and resources.
  name: Fairway Mortgage API
  slug: fairway-mortgage-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fairway-independent-mortgage/llms/fairway-independent-mortgage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fairway-independent-mortgage-llms.txt
- group: other
  href: https://artifacts.apis.io/fairway-independent-mortgage/hosts/fairway-independent-mortgage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairway-independent-mortgage-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairway-independent-mortgage/vendors/fairway-independent-mortgage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairway-independent-mortgage-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fairway.com/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.fairway.com/glossary/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fairway.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.fairway.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.fairway.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fairway.com/videos/nate-bisco-on-how-he-helps-fairway-teammates-in-onboarding
- group: auth
  href: https://artifacts.apis.io/fairway-independent-mortgage/security/fairway-independent-mortgage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairway-independent-mortgage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fairway.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.fairway.com/about-fairway
- group: company
  title: ''
  type: Careers
  url: https://www.fairway.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.fairway.com/contact-us/contact-us
coverage:
  checked: '2026-11-30'
  detail: The Fairway website renders its developer pages via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.fairway.com/get-started
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Fairway Independent Mortgage is a nationwide mortgage lender offering a variety of home loan products, including FHA, VA, conventional, and renovation loans. The company provides tools such as mortgage calculators, home affordability assessments, and resources for first‑time homebuyers. With a focus on customer service and community involvement, Fairway operates across the United States, supporting borrowers through the loan process from application to closing.
image: https://cdn.prod.website-files.com/6abaa4c628f0e1088624b8fe/6ae2324a648b9bce8e624d6a_OpenGraph.png
layout: provider
modified: '2026-11-29'
name: Fairway Independent Mortgage
nav: Providers
network: true
overview: 'Fairway Independent Mortgage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Lending, Home Loans, and Financial Services.


  Fairway Independent Mortgage''s developer surface includes getting-started guide and 13 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fairway Independent Mortgage Domain Security
  slug: fairway-independent-mortgage-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fairway-independent-mortgage
tags:
- Company
- Mortgage
- Lending
- Home Loans
- Financial Services
- USA
website: https://www.fairway.com/
---
