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
  href: https://artifacts.apis.io/orennia/llms/orennia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orennia-llms.txt
- group: other
  href: https://artifacts.apis.io/orennia/hosts/orennia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orennia-hosts.yml
- group: other
  href: https://artifacts.apis.io/orennia/vendors/orennia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orennia-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orennia.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://orennia.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orennia.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://orennia.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orennia
- group: auth
  href: https://artifacts.apis.io/orennia/security/orennia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orennia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orennia.com
coverage:
  checked: '2026-12-17'
  detail: The Orennia website provides marketing content but no public developer documentation or API specifications.
  evidence:
  - status: 200
    url: https://orennia.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Orennia is a technology company that provides innovative solutions in the field of data integration and API management. The company focuses on delivering robust, scalable platforms that enable businesses to connect disparate systems, streamline workflows, and expose services securely. With a commitment to developer-friendly tools and comprehensive documentation, Orennia aims to empower enterprises to accelerate digital transformation and improve operational efficiency across various industries.
image: https://cdn.sanity.io/images/nllqq1pi/production/dd14df53377d624abeaa3955b224ffd1e5afdd06-3008x2560.png?rect=0,152,3008,2256&w=400&h=300
layout: provider
modified: '2026-12-17'
name: Orennia
nav: Providers
network: true
overview: 'Orennia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Data Integration, API Management, Developer Tools, Cloud Services, and Enterprise Software.


  Orennia''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orennia Domain Security
  slug: orennia-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: orennia
tags:
- Data Integration
- API Management
- Developer Tools
- Cloud Services
- Enterprise Software
website: https://orennia.com
---
