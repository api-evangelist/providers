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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/exagridsystems/llms/exagridsystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exagridsystems-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://www.exagrid.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exagrid.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.exagrid.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.exagrid.com/media
- group: other
  href: https://artifacts.apis.io/exagridsystems/hosts/exagridsystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exagridsystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/exagridsystems/vendors/exagridsystems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exagridsystems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/exagridsystems/security/exagridsystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exagridsystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.exagrid.com/
coverage:
  checked: '2026-12-21'
  detail: public website provides pricing page but no API spec
  evidence:
  - status: 0
    url: https://api.exagrid.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Exagridsystems was identified as a stub entry during the API Evangelist harvest process. Attempts to locate an official corporate website or authoritative online presence for Exagridsystems returned no successful HTTP responses, and no verifiable domain could be confirmed. Consequently, detailed public information about the company’s offerings, branding, or contact channels is currently unavailable.
image: https://www.exagrid.com/wp-content/uploads/My-project-1.png
layout: provider
modified: '2026-12-01'
name: Exagridsystems
nav: Providers
network: true
overview: 'Exagridsystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Grid, IoT, and Infrastructure.


  Exagridsystems'' developer surface includes support, pricing, and 7 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exagridsystems Domain Security
  slug: exagridsystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exagridsystems
tags:
- Company
- Energy
- Grid
- IoT
- Infrastructure
website: https://www.exagrid.com/
---
