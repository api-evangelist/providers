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
- group: agent
  href: https://artifacts.apis.io/vipmortgage/llms/vipmortgage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vipmortgage-llms.txt
- group: other
  href: https://artifacts.apis.io/vipmortgage/hosts/vipmortgage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vipmortgage-hosts.yml
- group: other
  href: https://artifacts.apis.io/vipmortgage/vendors/vipmortgage-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vipmortgage-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vipmtginc.com/terms-and-conditions/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.vipmtginc.com/
- group: auth
  href: https://artifacts.apis.io/vipmortgage/security/vipmortgage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vipmortgage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vipmtginc.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vipmtginc.com/privacy-policy/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://vipmtginc.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vipmortgage, operating as V.I.P. Mortgage, Inc., is a mortgage lender founded in 2006 in Scottsdale. The company offers a range of home loan products including purchase, refinance, and construction financing, serving borrowers across 47 states. Their mission is to simplify the mortgage process with a digital platform that provides loan calculators, borrower portals, and personalized support. VIP Mortgage emphasizes security, transparency, and a customer‑focused experience, aiming to help first‑time homebuyers, seasoned homeowners, and builders achieve their homeownership goals.
image: https://www.vipmtginc.com/wp-content/uploads/vip_website_share_image.png
layout: provider
modified: '2026-12-24'
name: Vipmortgage
nav: Providers
network: true
overview: 'Vipmortgage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Lending, Home Loans, and Financial Services.


  Vipmortgage''s developer surface includes documentation and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vipmortgage Domain Security
  slug: vipmortgage-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vipmortgage
tags:
- Company
- Mortgage
- Lending
- Home Loans
- Financial Services
website: https://vipmtginc.com
---
