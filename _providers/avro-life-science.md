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
- group: other
  href: https://artifacts.apis.io/avro-life-science/hosts/avro-life-science-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avro-life-science-hosts.yml
- group: other
  href: https://artifacts.apis.io/avro-life-science/vendors/avro-life-science-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avro-life-science-vendors.yml
- group: auth
  href: https://artifacts.apis.io/avro-life-science/security/avro-life-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avro-life-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://avrolifesci.com
coverage:
  checked: '2026-12-10'
  detail: Documentation pages return 404 and redirect to Webflow site with no machine‑readable spec.
  evidence:
  - status: 301
    url: https://www.avrolifesci.com/openapi.json
  - status: 301
    url: https://www.avrolifesci.com/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-09'
description: Avro Life Science is a clinical‑stage biotechnology company focused on developing innovative topical platform technologies that enable novel classes of drugs to be passively delivered into the skin. By redefining the skin as a therapeutic vector, Avro aims to create first‑in‑class therapies for dermatological conditions, leveraging its proprietary pipeline platforms such as TopiqIL and TransdermIL. Backed by Y Combinator, Bayer, and the Thiel Fellowship, the company is advancing multiple candidates through pre‑clinical and early clinical stages, with a mission to transform medical dermatology.
image: https://image.freepik.com/free-photo/science-background-with-molecule-atom_36845-80.jpg
layout: provider
modified: '2026-12-09'
name: Avro Life Science
nav: Providers
network: true
overview: Avro Life Science is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Dermatology, Clinical Stage, Platform, and Y Combinator.
random_paper: 36
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Avro Life Science Domain Security
  slug: avro-life-science-domain-security
  summary_line: TLSv1.3 · HSTS
slug: avro-life-science
tags:
- Biotechnology
- Dermatology
- Clinical Stage
- Platform
- Y Combinator
website: http://avrolifesci.com
---
