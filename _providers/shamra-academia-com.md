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
  href: https://artifacts.apis.io/shamra-academia-com/hosts/shamra-academia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shamra-academia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shamra-academia-com/vendors/shamra-academia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shamra-academia-com-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://shamra-academia.com/playground
- group: start
  title: ''
  type: Login
  url: https://shamra-academia.com/login
- group: auth
  href: https://artifacts.apis.io/shamra-academia-com/security/shamra-academia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shamra-academia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shamra-academia.com/
- group: company
  title: ''
  type: Blog
  url: https://shamra-academia.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://shamra-academia.com/about-references
- group: operate
  title: ''
  type: Support
  url: https://shamra-academia.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shamra-academia.com/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://shamra-academia.com/mcp
  - status: 200
    url: https://shamra-academia.com/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Shamra Academia provides AI‑enhanced scientific research tools, including reference management, AI‑assisted writing, PDF handling, translation, and plagiarism detection. The platform offers a personal academic library, smart organization of references, AI‑generated summaries, and citation export in multiple formats, targeting researchers and students seeking efficient literature workflows.
image: https://shamra-academia.com/bundles/syndexacademic/images/academiaLogoNew_300.jpg
layout: provider
modified: '2026-11-24'
name: Shamra Academia
nav: Providers
network: true
overview: 'Shamra Academia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Academic Tools, Artificial Intelligence, Research, Reference Management, and Writing Assistance.


  Shamra Academia''s developer surface includes sandbox, engineering blog, documentation, support, and 6 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.08
      facet: regulatory
      mean: 18.4
      score: 4.5
      weight: 0.15
    base: 13.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shamra Academia Domain Security
  slug: shamra-academia-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shamra-academia-com
tags:
- Academic Tools
- Artificial Intelligence
- Research
- Reference Management
- Writing Assistance
website: https://shamra-academia.com/
---
