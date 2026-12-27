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
  href: https://artifacts.apis.io/oeradio-at/llms/oeradio-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oeradio-at-llms.txt
- group: other
  href: https://artifacts.apis.io/oeradio-at/hosts/oeradio-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oeradio-at-hosts.yml
- group: other
  href: https://artifacts.apis.io/oeradio-at/vendors/oeradio-at-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oeradio-at-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oeradio.at/datenschutz/
- group: auth
  href: https://artifacts.apis.io/oeradio-at/security/oeradio-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oeradio-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oeradio.at/
- group: start
  title: ''
  type: GettingStarted
  url: https://oeradio.at/ueber-uns/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 200
    url: https://oeradio.at/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OERadio.at is an independent platform for amateur radio enthusiasts, offering articles, tutorials, community forums, and resources covering classic ham radio, LoRa, Wi‑Fi, digital modes, and related technologies. It aims to foster an open community where knowledge is shared, activities are highlighted, and hobbyists of all experience levels can collaborate, build, and learn together.
image: https://oeradio.at/wp-content/uploads/2026/01/oeradiologo.png
layout: provider
modified: '2026-11-19'
name: OERadio
nav: Providers
network: true
overview: 'OERadio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Amateur Radio, Community, Tutorials, Open Source, and Education.


  OERadio''s developer surface includes getting-started guide and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OERadio Domain Security
  slug: oeradio-at-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oeradio-at
tags:
- Amateur Radio
- Community
- Tutorials
- Open Source
- Education
website: https://oeradio.at/
---
