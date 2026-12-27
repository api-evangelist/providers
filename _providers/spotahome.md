---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/spotahome/llms/spotahome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spotahome-llms.txt
- group: agent
  href: https://artifacts.apis.io/spotahome/well-known/spotahome-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spotahome-well-known.yml
- group: other
  href: https://artifacts.apis.io/spotahome/hosts/spotahome-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spotahome-hosts.yml
- group: other
  href: https://artifacts.apis.io/spotahome/vendors/spotahome-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spotahome-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spotahome/security/spotahome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spotahome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spotahome.com/
- group: company
  title: ''
  type: About
  url: https://www.spotahome.com/about-us
- group: other
  title: ''
  type: HowItWorks
  url: https://www.spotahome.com/how-it-works
- group: operate
  title: ''
  type: HelpCenter
  url: https://spotahome.zohodesk.com/portal/en/kb/help-center/tenant
- group: operate
  title: ''
  type: Contact
  url: https://www.spotahome.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.spotahome.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.spotahome.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.spotahome.com/careers
- group: company
  title: ''
  type: Partners
  url: https://www.spotahome.com/become-a-partner-of-spotahome
- group: start
  title: ''
  type: Login
  url: https://landlord.spotahome.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spotahome.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spotahome.com/privacy-policies
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spotahome
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spotahome
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Spotahome
created: '2026-12-23'
description: Spotahome is an online rental marketplace founded in Madrid in 2014 that lets tenants find and book mid- and long-term rentals, including furnished apartments, shared rooms, studios and student residences, 100% online from verified landlords across European cities. Landlords and property managers publish listings through its landlord platform and partner program. Backed by Kleiner Perkins; no public developer API or developer portal is published on its site.
image: https://assets.spotahome.com/th_main.png
layout: provider
modified: '2026-12-23'
name: Spotahome
nav: Providers
network: true
overview: 'Spotahome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Rentals, Marketplace, and Housing.


  Spotahome''s developer surface includes engineering blog and 19 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 14.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.03
  coverage:
    artifact_dirs: 10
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
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spotahome Domain Security
  slug: spotahome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spotahome
tags:
- Company
- Real Estate
- Rentals
- Marketplace
- Housing
- PropTech
- Student Housing
website: https://www.spotahome.com/
---
