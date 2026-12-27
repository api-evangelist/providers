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
  href: https://artifacts.apis.io/cadmiumcd/llms/cadmiumcd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cadmiumcd-llms.txt
- group: other
  href: https://artifacts.apis.io/cadmiumcd/hosts/cadmiumcd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cadmiumcd-hosts.yml
- group: other
  href: https://artifacts.apis.io/cadmiumcd/vendors/cadmiumcd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cadmiumcd-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gocadmium.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gocadmium.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gocadmium.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.gocadmium.com/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoCadmium
- group: auth
  href: https://artifacts.apis.io/cadmiumcd/security/cadmiumcd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cadmiumcd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gocadmium.com/
- group: operate
  title: ''
  type: Support
  url: https://www.gocadmium.com/cadmium-trust-center
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.gocadmium.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gocadmium.com/request-a-demo
coverage:
  checked: '2026-11-16'
  detail: The provider's website and support pages contain no public developer documentation or machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.gocadmium.com/
  reason: no-developer-program
  state: none
created: '2026-11-16'
description: Cadmium provides event management and education solutions for associations, higher education, and medical institutions. Their platform includes event registration, speaker management, exhibitor management, virtual and hybrid event tools, and learning management systems such as EthosCE and Elevate. Customers praise Cadmium for comprehensive features, flexibility, and strong customer service, highlighting ease of logistics and responsive support.
image: https://cdn.prod.website-files.com/6633d24ec81e27522344e830/683dad835c685f6331a77ce4_46de6138d3797254cde5aae44fb5079a_Cadmium.png
layout: provider
modified: '2026-11-16'
name: Cadmium
nav: Providers
network: true
overview: 'Cadmium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Event Management, Education, Associations, LMS, and Virtual Events.


  Cadmium''s developer surface includes support, getting-started guide, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.31
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cadmiumcd/cadmiumcd-2026-12-08T195139.png
security:
- kind: domain-security
  name: Cadmium Domain Security
  slug: cadmiumcd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cadmiumcd
tags:
- Event Management
- Education
- Associations
- LMS
- Virtual Events
website: https://www.gocadmium.com/
---
