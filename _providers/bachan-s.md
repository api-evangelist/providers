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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bachan-s/llms/bachan-s-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bachan-s-llms.txt
- group: agent
  href: https://artifacts.apis.io/bachan-s/well-known/bachan-s-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bachan-s-well-known.yml
- group: other
  href: https://artifacts.apis.io/bachan-s/hosts/bachan-s-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bachan-s-hosts.yml
- group: other
  href: https://artifacts.apis.io/bachan-s/vendors/bachan-s-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bachan-s-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bachans.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bachans.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://bachans.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://bachans.com/account/login
- group: auth
  href: https://artifacts.apis.io/bachan-s/security/bachan-s-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bachan-s-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bachans.com/
- group: company
  title: ''
  type: Blog
  url: https://bachans.com/blogs/recipes
- group: commercial
  href: https://artifacts.apis.io/bachan-s/terms/bachan-s-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bachan-s-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bachan-s/privacy/bachan-s-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bachan-s-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bachan-s/eligibility/bachan-s-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bachan-s-eligibility.yml
coverage:
  checked: '2026-09-27'
  detail: The provider's website is a Shopify storefront with no machine‑readable API specification.
  evidence:
  - status: 404
    url: https://bachans.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Bachan's is a specialty food company based in Japan, offering authentic Japanese barbecue sauces and related products. The brand emphasizes traditional family recipes, high-quality ingredients, and a unique octopus-themed branding. Their online store provides a range of sauce flavors, merchandise, and recipe guides, catering to both home cooks and culinary enthusiasts worldwide.
image: http://bachans.com/cdn/shop/files/Untitled-1_56a64f86-c01e-4ae9-80ed-e68721d97e60.png?v=1767645105
layout: provider
modified: '2026-09-27'
name: Bachan's
nav: Providers
network: true
overview: 'Bachan''s is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Sauce, Japanese, E-Commerce, and Specialty.


  Bachan''s'' developer surface includes engineering blog and 13 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.0
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/bachan-s/bachan-s-2026-10-11T101427.png
security:
- kind: domain-security
  name: Bachan's Domain Security
  slug: bachan-s-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bachan-s
tags:
- Food
- Sauce
- Japanese
- E-Commerce
- Specialty
website: https://bachans.com/
---
