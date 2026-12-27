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
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.solarsquare.in/
- group: agent
  href: https://artifacts.apis.io/solarsquare/llms/solarsquare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solarsquare-llms.txt
- group: other
  href: https://artifacts.apis.io/solarsquare/hosts/solarsquare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solarsquare-hosts.yml
- group: other
  href: https://artifacts.apis.io/solarsquare/vendors/solarsquare-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solarsquare-vendors.yml
- group: auth
  href: https://artifacts.apis.io/solarsquare/security/solarsquare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solarsquare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solarsquare.in/
- group: company
  title: ''
  type: Blog
  url: https://www.solarsquare.in/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.solarsquare.in/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solarsquare.in/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solarsquare.in/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solarsquare-energy-private-limited
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.solarsquare.in/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: SolarSquare is a rooftop solar installer whose site, llms.txt and sitemap list only marketing, subsidy and city pages with no developer docs, and portal.solarsquare.in renders an internal "Dashboards" app that shows "404 - Page Not Found!" while dashboard.solarsquare.in is an internal performance dashboard behind sign-in.
  evidence:
  - status: 200
    url: https://www.solarsquare.in/
  - status: 200
    url: https://www.solarsquare.in/llms.txt
  - status: 200
    url: https://portal.solarsquare.in/
  - status: 200
    url: https://dashboard.solarsquare.in/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SolarSquare (SolarSquare Energy Private Limited, Mumbai) is an Indian residential rooftop solar company that designs, installs and maintains solar power systems for homes and housing societies, helps customers access subsidies such as the PM Surya Ghar Muft Bijli Yojana, and offers financing through lending partners and maintenance plans. It is backed by Lightspeed Venture Partners. The company publishes no public developer API; its machine-readable surface is its website, llms.txt and a WordPress content site.
image: https://cdn.solarsquare.in/blog/wp-content/uploads/2026/09/29121518/logo.webp
layout: provider
modified: '2026-12-23'
name: SolarSquare
nav: Providers
network: true
overview: 'SolarSquare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar Energy, Renewable Energy, Clean Technology, and Rooftop Solar.


  SolarSquare''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 13.2
      score: 12.2
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SolarSquare Domain Security
  slug: solarsquare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solarsquare
tags:
- Company
- Solar Energy
- Renewable Energy
- Clean Technology
- Rooftop Solar
- India
website: https://www.solarsquare.in/
---
