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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ailaindices/llms/ailaindices-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ailaindices-llms.txt
- group: other
  href: https://artifacts.apis.io/ailaindices/hosts/ailaindices-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ailaindices-hosts.yml
- group: other
  href: https://artifacts.apis.io/ailaindices/vendors/ailaindices-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ailaindices-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.opal-ai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.opal-ai.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.opal-ai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opal-ai
- group: auth
  href: https://artifacts.apis.io/ailaindices/security/ailaindices-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ailaindices-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opal-ai.com/
coverage:
  checked: '2026-10-19'
  detail: API spec endpoints on api.opal-ai.com return 403 Forbidden, providing no machine‑readable OpenAPI document.
  evidence:
  - status: 403
    url: https://api.opal-ai.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: OPALai (OpalAi) provides spatial AI solutions that transform physical world data into actionable insights. Their platform offers fire‑vision wildfire risk forecasting, urban analysis, 3D scanning to BIM, and AI‑driven tools for smart cities, enterprises, and emergency services. Backed by the National Science Foundation and leading universities, OpalAi delivers predictive analytics, spatial data processing, and cloud‑based services to help organizations mitigate risk and optimize urban environments.
image: https://static.wixstatic.com/media/b0577a_3b90f5fb2c86461bb3eb8f2e1c89dbc8%7Emv2.png/v1/fit/w_2500,h_1330,al_c/b0577a_3b90f5fb2c86461bb3eb8f2e1c89dbc8%7Emv2.png
layout: provider
modified: '2026-10-19'
name: OPALai
nav: Providers
network: true
overview: 'OPALai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Spatial Analytics, Fire-Intelligence, Urban Planning, and 3D Scanning.


  OPALai''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.26
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ailaindices/ailaindices-2026-11-03T120504.png
security:
- kind: domain-security
  name: OPALai Domain Security
  slug: ailaindices-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ailaindices
tags:
- Artificial Intelligence
- Spatial Analytics
- Fire-Intelligence
- Urban Planning
- 3D Scanning
website: https://www.opal-ai.com/
---
