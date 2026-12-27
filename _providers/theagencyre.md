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
- group: other
  href: https://artifacts.apis.io/theagencyre/hosts/theagencyre-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theagencyre-hosts.yml
- group: other
  href: https://artifacts.apis.io/theagencyre/vendors/theagencyre-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theagencyre-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TheAgencyRE
- group: auth
  href: https://artifacts.apis.io/theagencyre/security/theagencyre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theagencyre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theagencyre.com/
- group: company
  title: ''
  type: About
  url: https://www.theagencyre.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://blog.theagencyre.com/
- group: operate
  title: ''
  type: Support
  url: https://www.theagencyre.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://www.theagencyre.com/dashboard/Access.aspx?mode=HomeLogin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theagencyre.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theagencyre.com/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.theagencyre.com/careers
- group: company
  title: ''
  type: Press
  url: https://www.theagencyre.com/press
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-agency-re
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/TheAgencyRE
created: '2026-12-23'
description: The Agency (theagencyre.com) is a global boutique luxury real estate brokerage founded in Beverly Hills by CEO Mauricio Umansky and a team of founding partners. It represents luxury homes and properties for sale and rent across prime markets worldwide through company-owned and franchised offices, and runs in-house creative, public relations and technology divisions, The Agency Journal blog and a print magazine. Surfaced via the API Evangelist harvest backlog (secondary-market).
image: https://www.theagencyre.com/blog/wp-content/uploads/2023/07/agency-logo.png
layout: provider
modified: '2026-12-24'
name: The Agency
nav: Providers
network: true
overview: 'The Agency is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Luxury Real Estate, Brokerage, and Franchising.


  The Agency''s developer surface includes engineering blog, support, YouTube channel, and 12 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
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
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Agency Domain Security
  slug: theagencyre-domain-security
  summary_line: TLSv1.2 · DMARC
slug: theagencyre
tags:
- Company
- Real Estate
- Luxury Real Estate
- Brokerage
- Franchising
- Property Listings
website: https://www.theagencyre.com/
---
