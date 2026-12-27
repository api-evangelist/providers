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
  href: https://artifacts.apis.io/memic-innovative-surgery/hosts/memic-innovative-surgery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memic-innovative-surgery-hosts.yml
- group: other
  href: https://artifacts.apis.io/memic-innovative-surgery/vendors/memic-innovative-surgery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memic-innovative-surgery-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.momentissurgical.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.momentissurgical.com/news/michael-conditt-phd-at-srs-2022/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/memic-innovative-surgery/security/memic-innovative-surgery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memic-innovative-surgery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.momentissurgical.com/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing known API hosts and the website.
  evidence:
  - status: 0
    url: https://api.momentissurgical.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Momentis Surgical develops and sells the Anovo™ Surgical System, a two‑armed robotic platform that provides 360‑degree articulation for minimally invasive, transvaginal benign procedures. The system is intended for use by trained physicians in operating rooms to perform hysterectomy, salpingectomy, oophorectomy and related surgeries on adult patients. Momentis markets the system directly to hospitals and surgical centers seeking a small‑footprint, cost‑effective robotic solution.
image: https://www.momentissurgical.com/wp-content/uploads/2022/11/Momentis-Surgical.png
layout: provider
modified: '2026-12-15'
name: Momentis Surgical
nav: Providers
network: true
overview: Momentis Surgical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Surgical Robotics, Minimally Invasive Surgery, Medical Devices, Robotic Surgery, and Transvaginal Surgery.
random_paper: 9
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 12.1
      score: 4.1
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Momentis Surgical Domain Security
  slug: memic-innovative-surgery-domain-security
  summary_line: TLSv1.3 · DMARC
slug: memic-innovative-surgery
tags:
- Surgical Robotics
- Minimally Invasive Surgery
- Medical Devices
- Robotic Surgery
- Transvaginal Surgery
website: https://www.momentissurgical.com/
---
