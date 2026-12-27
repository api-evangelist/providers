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
- group: agent
  href: https://artifacts.apis.io/biosqueeze/llms/biosqueeze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biosqueeze-llms.txt
- group: other
  href: https://artifacts.apis.io/biosqueeze/hosts/biosqueeze-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biosqueeze-hosts.yml
- group: other
  href: https://artifacts.apis.io/biosqueeze/vendors/biosqueeze-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biosqueeze-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biosqueeze.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://biosqueeze.com/team
- group: company
  title: ''
  type: Blog
  url: https://biosqueeze.com/blog
- group: auth
  href: https://artifacts.apis.io/biosqueeze/security/biosqueeze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biosqueeze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biosqueeze.com
- group: other
  href: https://artifacts.apis.io/biosqueeze/privacy/biosqueeze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biosqueeze-privacy-policy.yml
coverage:
  checked: '2026-09-28'
  detail: No API surface discovered; attempts to fetch OpenAPI spec at https://api.biosqueeze.com/openapi.json returned no content.
  evidence:
  - status: 0
    url: https://api.biosqueeze.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-09-28'
description: BioSqueeze is a biomineralization platform company that provides engineered solutions for challenging subsurface problems across energy, defense, mining, infrastructure, and environmental sectors. By strengthening soils, sealing fluid pathways, and healing fractures, BioSqueeze enables increased bearing capacity, leak control, and infrastructure repair, with over 400 field deployments worldwide.
image: https://biosqueeze.com/assets/platform-home-subsurface.jpg
layout: provider
modified: '2026-09-28'
name: Biosqueeze
nav: Providers
network: true
overview: 'Biosqueeze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biomineralization, Subsurface Engineering, Energy, Defense, and Mining.


  Biosqueeze''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.6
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biosqueeze/biosqueeze-2026-10-11T102335.png
security:
- kind: domain-security
  name: Biosqueeze Domain Security
  slug: biosqueeze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biosqueeze
tags:
- Biomineralization
- Subsurface Engineering
- Energy
- Defense
- Mining
- Infrastructure
- Environmental
website: https://biosqueeze.com
---
