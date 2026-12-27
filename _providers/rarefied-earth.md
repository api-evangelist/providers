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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rarefied-earth/llms/rarefied-earth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rarefied-earth-llms.txt
- group: agent
  href: https://artifacts.apis.io/rarefied-earth/well-known/rarefied-earth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rarefied-earth-well-known.yml
- group: other
  href: https://artifacts.apis.io/rarefied-earth/hosts/rarefied-earth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rarefied-earth-hosts.yml
- group: other
  href: https://artifacts.apis.io/rarefied-earth/vendors/rarefied-earth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rarefied-earth-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://rarefied.earth/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rarefied.earth/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rarefied.earth/privacy/
- group: auth
  href: https://artifacts.apis.io/rarefied-earth/security/rarefied-earth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rarefied-earth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rarefied.earth/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rarefied.earth/groundwork/
- group: docs
  title: ''
  type: Documentation
  url: https://rarefied.earth/groundwork/
- group: operate
  title: ''
  type: Support
  url: https://rarefied.earth/#contact
- group: start
  title: ''
  type: SignUp
  url: https://admin.rarefied.earth/sign-up
- group: start
  title: ''
  type: Login
  url: https://admin.rarefied.earth/sign-in
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found on the documented developer portal.
  evidence:
  - status: 200
    url: https://rarefied.earth/groundwork/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Rarefied Earth is an AI-systems implementation firm for operating companies, offering workflow automation, agent systems, and an operating substrate built on senior engineering credentials. They serve heavy civil and construction-adjacent clients, providing engineering‑grade AI solutions, multi‑agent orchestration, and productized operating platforms. Founded in 2018, the company is based in St. Petersburg, FL, and focuses on civil, structural, and forensic engineering applications integrated with advanced AI technologies.
image: https://rarefied.earth/og.png
layout: provider
modified: '2026-11-22'
name: Rarefied Earth
nav: Providers
network: true
overview: 'Rarefied Earth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Engineering, Automation, Civil Engineering, and Consulting.


  Rarefied Earth''s developer surface includes documentation, support, signup flow, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 16.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rarefied Earth Domain Security
  slug: rarefied-earth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rarefied-earth
tags:
- Artificial Intelligence
- Engineering
- Automation
- Civil Engineering
- Consulting
website: https://rarefied.earth/
---
