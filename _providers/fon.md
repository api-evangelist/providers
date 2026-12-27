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
  href: https://artifacts.apis.io/fon/hosts/fon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fon-hosts.yml
- group: other
  href: https://artifacts.apis.io/fon/vendors/fon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fon-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fon/security/fon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fon.com/
coverage:
  checked: '2026-12-16'
  detail: The site provides no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://fon.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Fon is a global Wi‑Fi network provider that builds the world’s largest Wi‑Fi infrastructure by connecting individuals, carriers and Wi‑Fi providers. Through its community‑driven approach, Fon enables seamless, secure Wi‑Fi access at millions of hotspots worldwide, offering carrier‑grade solutions for operators and managed service providers to deploy and manage Wi‑Fi services at scale. The company’s mission is to make Wi‑Fi connectivity ubiquitous, simple, and reliable for users everywhere.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_1ktcznhj4z9mktr78z2wrj1esy/cb3fd3b350914fd66bf1a14f1e8543be_1797025891665.png
layout: provider
modified: '2026-12-16'
name: Fon
nav: Providers
network: true
overview: Fon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wi-Fi, Carrier Services, and Managed Service Providers.
random_paper: 3
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.7
      facet: regulatory
      mean: 20.4
      score: 2.4
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 1.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fon Domain Security
  slug: fon-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fon
tags:
- Wi-Fi
- Carrier Services
- Managed Service Providers
website: https://fon.com/
---
