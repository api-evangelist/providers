---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API for Community Phone services, documented at the help site.
  name: Community Phone API
  slug: community-phone-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/community-phone-company/plans/community-phone-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/community-phone-company-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/community-phone-company/llms/community-phone-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/community-phone-company-llms.txt
- group: other
  href: https://artifacts.apis.io/community-phone-company/hosts/community-phone-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/community-phone-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/community-phone-company/vendors/community-phone-company-vendors.yml
  title: ''
  type: Vendors
  url: vendors/community-phone-company-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.communityphone.org/sign-up
- group: company
  title: ''
  type: Newsroom
  url: https://www.communityphone.org/about/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.communityphone.org/migration/how-to-setup-your-answering-machine
- group: docs
  title: ''
  type: Documentation
  url: https://help.communityphone.org/
- group: auth
  href: https://artifacts.apis.io/community-phone-company/security/community-phone-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/community-phone-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.communityphone.org/
- group: company
  title: ''
  type: Blog
  url: https://www.communityphone.org/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.communityphone.org/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.communityphone.org/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.communityphone.org/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.communityphone.org/contact
coverage:
  checked: '2026-12-14'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found despite probing known locations.
  evidence:
  - status: 0
    url: https://api.communityphone.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Community Phone Company provides reliable home and business telephone service across the United States, emphasizing simple pricing, high call quality, and customer‑centric support. Founded with a mission to replace impersonal telecom giants, it offers plans starting at $45 per month, serves over 30,000 customers in all 50 states, and boasts a 4.7 rating on Trustpilot. The company highlights its commitment to no‑spam calls, transparent contracts, and community values, as described on its About page.
image: https://www.communityphone.org/img/og/og-default.jpg
layout: provider
modified: '2026-12-14'
name: Community Phone Company
nav: Providers
network: true
overview: 'Community Phone Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Phone Service, United States, Residential, and Business.


  Community Phone Company''s developer surface includes signup flow, getting-started guide, documentation, engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: Community Phone Company Plans Pricing
  plan_count: 1
  slug: community-phone-company-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 20.4
      score: 9.9
      weight: 0.15
    base: 22.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Community Phone Company Domain Security
  slug: community-phone-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: community-phone-company
tags:
- Telecommunications
- Phone Service
- United States
- Residential
- Business
website: https://www.communityphone.org/
---
