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
  href: https://artifacts.apis.io/megakaryon/hosts/megakaryon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/megakaryon-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.megakaryon.com/privacy/
- group: auth
  href: https://artifacts.apis.io/megakaryon/security/megakaryon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/megakaryon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.megakaryon.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.megakaryon.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Megakaryon (株式会社メガカリオン) is a Japanese biotechnology company focused on developing platelet production technologies using induced pluripotent stem cells (iPS). Their mission is to create a second innovation in transfusion medicine by enabling scalable, safe platelet supplies for patients. The company leverages advanced cell‑culture methods to generate functional platelets, aiming to address shortages in blood donations and improve treatment outcomes for bleeding disorders and chemotherapy patients.
layout: provider
modified: '2026-12-15'
name: Megakaryon
nav: Providers
network: true
overview: Megakaryon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, IP, Platelets, Transfusion Medicine, and Japan.
random_paper: 30
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Megakaryon Domain Security
  slug: megakaryon-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: megakaryon
tags:
- Biotechnology
- IP
- Platelets
- Transfusion Medicine
- Japan
website: https://www.megakaryon.com/
---
