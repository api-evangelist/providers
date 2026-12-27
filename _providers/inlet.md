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
api_count: 1
apis:
- description: Inlet provides AI‑powered timekeeping automation API documented at the developer portal.
  name: Inlet API
  slug: inlet-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/inlet/llms/inlet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inlet-llms.txt
- group: agent
  href: https://artifacts.apis.io/inlet/well-known/inlet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inlet-well-known.yml
- group: other
  href: https://artifacts.apis.io/inlet/hosts/inlet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inlet-hosts.yml
- group: other
  href: https://artifacts.apis.io/inlet/vendors/inlet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inlet-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.inletai.com/accounts/login/?next=/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inletai.com/
- group: auth
  href: https://artifacts.apis.io/inlet/security/inlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inlet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inletai.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inletai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inletai.com/terms
coverage:
  checked: '2026-12-17'
  detail: Docs are public but no OpenAPI/AsyncAPI/GraphQL spec could be found despite probing known paths and llms.txt index.
  evidence:
  - status: 200
    url: https://docs.inletai.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Inlet provides AI‑powered timekeeping automation for law firms, capturing billable work across desktop applications and drafting accurate time entries. The platform integrates with popular legal practice tools such as Clio, MyCase, Outlook, Word, Gmail, and more, offering a 14‑day free trial and enterprise‑grade security. By eliminating manual entry, Inlet helps firms increase billable hours, reduce administrative overhead, and gain actionable insights into productivity.
image: https://www.inletai.com/images/inlet-opengraph.png
layout: provider
modified: '2026-12-17'
name: Inlet
nav: Providers
network: true
overview: 'Inlet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Timekeeping, Legal Tech, and Automation.


  Inlet''s developer surface includes documentation and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 13.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Inlet Domain Security
  slug: inlet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inlet
tags:
- Company
- Artificial Intelligence
- Timekeeping
- Legal Tech
- Automation
website: https://inletai.com
---
