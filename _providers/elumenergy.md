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
api_count: 1
apis:
- description: Developer portal for Elum Energy providing access to orders, support tickets, eCare and Elum Academy.
  name: Elum Energy API
  slug: elum-energy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/elumenergy/vendors/elumenergy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/elumenergy-vendors.yml
- group: agent
  href: https://artifacts.apis.io/elumenergy/llms/elumenergy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elumenergy-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://elum-energy.com/help-center/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elum-energy.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.elum-energy.com/
- group: company
  title: ''
  type: Blog
  url: https://elum-energy.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elum-energy
- group: other
  href: https://artifacts.apis.io/elumenergy/hosts/elumenergy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/elumenergy-hosts.yml
- group: auth
  href: https://artifacts.apis.io/elumenergy/security/elumenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elumenergy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elum-energy.com/
coverage:
  checked: '2026-12-22'
  detail: 'Checked 2026-12-22: Elum Energy''s developer portal (portal.elum-energy.com) redirects every visitor to a member login, so its API documentation is visible only to signed-in customers. The company site elum-energy.com answers 200. Replaces a pre-flight derivation that read an EquityZen listing as the company''s front door.'
  evidence:
  - status: 302
    url: https://portal.elum-energy.com/
  - status: 200
    url: https://elum-energy.com/
  reason: auth-required
  state: gated
created: '2026-12-01'
description: Elum Energy provides supervision and control solutions for solar power installations, offering hardware and cloud platforms that enable monitoring, remote control, and performance analysis. Its products target EPCs, IPPs, commercial‑and‑industrial operators, microgrid developers, and utility‑scale solar projects worldwide.
image: https://elum-energy.com/wp-content/uploads/2023/10/solar-controllers-and-casing-by-elum-energy.png
layout: provider
modified: '2026-12-01'
name: Elumenergy
nav: Providers
network: true
overview: 'Elumenergy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Solar, Monitoring, Control, EPC, and IPP.


  Elumenergy''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 13.2
      score: 6.9
      weight: 0.15
    base: 12.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.4
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Elumenergy Domain Security
  slug: elumenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elumenergy
tags:
- Solar
- Monitoring
- Control
- EPC
- IPP
- Microgrids
- Utility Scale
- Renewable Integration
website: https://elum-energy.com/
---
