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
  title: ''
  type: Leadership
  url: https://www.parametric.company/team
- group: agent
  href: https://artifacts.apis.io/parametric/llms/parametric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parametric-llms.txt
- group: other
  href: https://artifacts.apis.io/parametric/hosts/parametric-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parametric-hosts.yml
- group: other
  href: https://artifacts.apis.io/parametric/vendors/parametric-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parametric-vendors.yml
- group: auth
  href: https://artifacts.apis.io/parametric/security/parametric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parametric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parametric.company/
- group: company
  title: ''
  type: Blog
  url: https://www.parametric.company/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.parametric.company/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parametric.company/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parametric.company/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Parametric's sites (www.parametric.company and partner.parametric.company) describe a robots-as-a-service offering sold through a contact form and link no API, developer docs, SDK or spec; an undocumented api.parametric.company host answers 401 'Missing or invalid Authorization header' at its root and is recorded only as observed.
  evidence:
  - status: 200
    url: https://www.parametric.company/
  - status: 200
    url: https://www.parametric.company/llms.txt
  - status: 404
    url: https://www.parametric.company/docs
  - status: 404
    url: https://www.parametric.company/developers
  - status: 200
    url: https://partner.parametric.company/foundry
  - status: 401
    url: https://api.parametric.company/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Parametric (Parametric PBC) is a San Francisco public benefit corporation, backed by Y Combinator (F25), that builds commercial robots offered as a service. Its two-armed mobile robot (Bit on the main site, Mark on its partner site) learns repetitive warehouse work such as box assembly, case packing, pack out, taping and garment and towel folding, and works in fleets called Nests. Its Foundry service runs the fleet white-glove, with teleoperated assist, nightly policy retraining and live run monitoring for customers. Parametric publishes no public API, developer documentation or SDK; engagement is through a contact form.
image: https://www.parametric.company/img/og/default.png
layout: provider
modified: '2026-12-23'
name: Parametric
nav: Providers
network: true
overview: 'Parametric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Robots-as-a-Service, Warehouse Automation, and Autonomy.


  Parametric''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.75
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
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
  name: Parametric Domain Security
  slug: parametric-domain-security
  summary_line: TLSv1.3 · HSTS
slug: parametric
tags:
- Company
- Robotics
- Robots-as-a-Service
- Warehouse Automation
- Autonomy
- Physical AI
- Y Combinator
website: https://www.parametric.company/
---
