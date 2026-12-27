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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.orbital.tech/security
- group: agent
  href: https://artifacts.apis.io/orbitalwitness/llms/orbitalwitness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbitalwitness-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbitalwitness/well-known/orbitalwitness-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbitalwitness-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbitalwitness/hosts/orbitalwitness-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbitalwitness-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbitalwitness/vendors/orbitalwitness-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbitalwitness-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.orbital.tech/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbital.tech/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.orbital.tech/blog
- group: auth
  href: https://artifacts.apis.io/orbitalwitness/security/orbitalwitness-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orbitalwitness-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/orbitalwitness/security/orbitalwitness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbitalwitness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbitalwitness.com
coverage:
  checked: '2026-12-17'
  detail: The provider's website redirects to https://www.orbital.tech/ which contains no API documentation or machine-readable spec.
  evidence:
  - status: 200
    url: https://www.orbital.tech/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Orbitalwitness provides an AI-powered platform that streamlines commercial real estate legal workflows. By automating document review, property visualization, transaction execution, and coordination, it helps legal and property teams accelerate high‑stakes real‑estate transactions with greater clarity and control. The service targets real‑estate investors, developers, owners, managers, and corporate lease teams, offering tools to manage complex, document‑heavy deals efficiently.
image: https://cdn.prod.website-files.com/6a462f7758e73e174119a505/6a8cae4a4e43bf78a635cf04_Preview.png
layout: provider
modified: '2026-12-17'
name: Orbitalwitness
nav: Providers
network: true
overview: 'Orbitalwitness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Real Estate, Legal Tech, and Platform.


  Orbitalwitness'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbitalwitness Domain Security
  slug: orbitalwitness-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Orbitalwitness Trust Center
  slug: orbitalwitness-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: orbitalwitness
tags:
- Company
- Artificial Intelligence
- Real Estate
- Legal Tech
- Platform
website: https://orbitalwitness.com
---
