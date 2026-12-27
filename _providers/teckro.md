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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/teckro/llms/teckro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teckro-llms.txt
- group: other
  href: https://artifacts.apis.io/teckro/hosts/teckro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teckro-hosts.yml
- group: other
  href: https://artifacts.apis.io/teckro/vendors/teckro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teckro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teckro.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teckro.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teckro.com/privacy
- group: start
  title: ''
  type: Login
  url: https://platform.teckro.com/ui/web/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.teckro.com/
- group: auth
  href: https://artifacts.apis.io/teckro/security/teckro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teckro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teckro.com/
coverage:
  checked: '2026-12-23'
  detail: Help site provides documentation but no public OpenAPI, AsyncAPI, GraphQL, or gRPC specs were found.
  evidence:
  - status: 404
    url: https://api.teckro.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Teckro provides an AI‑powered platform that accelerates clinical trial delivery by improving site engagement, real‑time monitoring, and data‑driven insights. Founded in 2015, the Dublin‑based company helps life‑science sponsors run trials more efficiently, offering tools for patient data return, site performance analytics, and collaborative workflows across the trial lifecycle.
image: https://teckro.com/api/og?title=The+Only+Data-Driven+Site+Performance+Solution&type=&image=https%3A%2F%2Fcdn.sanity.io%2Fimages%2Fq3tvhjir%2Fstaging%2F6bcd9c52639c191d94b134df978ee0ed333ab2f0-466x143.svg%3Fw%3D380%26h%3D380%26fm%3Dpng%26fit%3Dmax%26crop%3Dcenter%26auto%3Dformat
layout: provider
modified: '2026-12-23'
name: Teckro
nav: Providers
network: true
overview: 'Teckro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical Trials, Artificial Intelligence, Life Sciences, Platform, and Dublin.


  Teckro''s developer surface includes documentation and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teckro Domain Security
  slug: teckro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: teckro
tags:
- Clinical Trials
- Artificial Intelligence
- Life Sciences
- Platform
- Dublin
website: https://teckro.com/
---
