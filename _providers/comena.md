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
- group: other
  href: https://artifacts.apis.io/comena/hosts/comena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comena-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comena.ai/datenschutz
- group: commercial
  title: ''
  type: Pricing
  url: https://comena.ai/produkt/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://dev.comena.ai/
- group: auth
  href: https://artifacts.apis.io/comena/security/comena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comena-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comena.ai
coverage:
  checked: '2026-12-14'
  detail: Provider's docs at dev.comena.ai return a 200 for /openapi.json but the file is not a valid OpenAPI document.
  evidence:
  - status: 200
    url: https://dev.comena.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Comena automates the daily business processes of wholesale trade, from order request to invoicing, directly within ERP systems. Leveraging AI agents, it captures orders, proposes pricing, and analyzes suppliers, streamlining operations for wholesalers.
image: https://framerusercontent.com/images/70VlCt0uU13k4nklSurBJ9FGkM.jpg
layout: provider
modified: '2026-12-14'
name: Comena
nav: Providers
network: true
overview: 'Comena is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wholesale, Artificial Intelligence, ERP, and Automation.


  Comena''s developer surface includes pricing, documentation, and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 10.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Comena Domain Security
  slug: comena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comena
tags:
- Company
- Wholesale
- Artificial Intelligence
- ERP
- Automation
website: https://comena.ai
---
