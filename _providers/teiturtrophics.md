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
  href: https://artifacts.apis.io/teiturtrophics/hosts/teiturtrophics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teiturtrophics-hosts.yml
- group: other
  href: https://artifacts.apis.io/teiturtrophics/vendors/teiturtrophics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teiturtrophics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.teiturtrophics.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.teiturtrophics.com/about-us/leadership
- group: auth
  href: https://artifacts.apis.io/teiturtrophics/security/teiturtrophics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teiturtrophics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teiturtrophics.com
coverage:
  checked: '2026-12-23'
  detail: No machine‑readable API specification was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.teiturtrophics.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Teiturtrophics (operating as Teitur Trophics) is a biotech company focused on developing innovative therapies for neurodegenerative diseases such as Parkinson’s disease, dementia with Lewy bodies, and hearing loss. Their mission is to preserve brain function and improve quality of life, aiming to deliver first‑in‑class peptide treatments like TT‑P34. The company conducts clinical trials, publishes scientific research, and collaborates with investors and research institutions to advance treatments for patients worldwide.
layout: provider
modified: '2026-12-23'
name: Teiturtrophics
nav: Providers
network: true
overview: Teiturtrophics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Neurodegenerative Diseases, Clinical Trials, Peptide Therapeutics, and Healthcare.
random_paper: 25
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teiturtrophics Domain Security
  slug: teiturtrophics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teiturtrophics
tags:
- Biotechnology
- Neurodegenerative Diseases
- Clinical Trials
- Peptide Therapeutics
- Healthcare
website: https://www.teiturtrophics.com
---
