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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/packlane/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/packlane/llms/packlane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/packlane-llms.txt
- group: other
  href: https://artifacts.apis.io/packlane/hosts/packlane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/packlane-hosts.yml
- group: other
  href: https://artifacts.apis.io/packlane/vendors/packlane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/packlane-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packlane.com/terms-tat
- group: operate
  title: ''
  type: Support
  url: https://packlane.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packlane.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://packlane.com/support/pricing-and-tax
- group: company
  title: ''
  type: Blog
  url: https://packlane.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Packlane
- group: auth
  href: https://artifacts.apis.io/packlane/security/packlane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packlane-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packlane.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://packlane.com
  - status: 403
    url: https://equityzen.com/company/packlane
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Packlane is an online custom packaging company that allows businesses and individuals to design, order, and receive custom printed boxes and packaging solutions. Their platform offers a range of box styles, materials, and design tools, with fast turnaround times and support services such as artwork checks and customer service. Packlane serves customers worldwide, providing an easy-to-use interface for creating branded packaging that enhances product presentation and shipping efficiency.
image: https://s1-ecp.packlane.com/StandardAluminum-01-4498.png
layout: provider
modified: '2026-12-18'
name: Packlane
nav: Providers
network: true
overview: 'Packlane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Custom Packaging, E-Commerce, Printing, and Design Tools.


  Packlane''s developer surface includes support, pricing, engineering blog, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Packlane Domain Security
  slug: packlane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: packlane
tags:
- Company
- Custom Packaging
- E-Commerce
- Printing
- Design Tools
website: https://packlane.com
---
