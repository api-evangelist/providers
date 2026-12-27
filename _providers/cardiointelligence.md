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
- description: Developer portal for Cardiointelligence offering API documentation and resources.
  name: Cardiointelligence API
  slug: cardiointelligence-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cardiointelligence/llms/cardiointelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardiointelligence-llms.txt
- group: other
  href: https://artifacts.apis.io/cardiointelligence/hosts/cardiointelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardiointelligence-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardio-i.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cardio-i.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.cardio-i.com/
- group: auth
  href: https://artifacts.apis.io/cardiointelligence/security/cardiointelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardiointelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cardio-i.com
- group: other
  href: https://artifacts.apis.io/cardiointelligence/privacy/cardiointelligence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardiointelligence-privacy-policy.yml
coverage:
  checked: '2026-10-07'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://dev.cardio-i.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Cardiointelligence (株式会社カルディオインテリジェンス) is a Japanese health‑tech company developing AI‑powered medical devices for cardiac diagnostics. Founded in 2019, it creates AI‑driven ECG analysis tools to support cardiologists, improve arrhythmia detection, and make heart‑disease care more accessible worldwide. The firm collaborates with clinicians and AI specialists, offering explainable AI solutions and pursuing innovative diagnostics for early detection and treatment of cardiovascular conditions.
image: https://www.cardio-i.com/wp-content/uploads/2021/08/ogp.jpg
layout: provider
modified: '2026-10-07'
name: Cardiointelligence
nav: Providers
network: true
overview: 'Cardiointelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Artificial Intelligence, Cardiology, and Japan.


  Cardiointelligence''s developer surface includes documentation and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 11.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cardiointelligence/cardiointelligence-2026-11-03T123317.png
security:
- kind: domain-security
  name: Cardiointelligence Domain Security
  slug: cardiointelligence-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cardiointelligence
tags:
- Company
- Health Tech
- Artificial Intelligence
- Cardiology
- Japan
website: https://www.cardio-i.com
---
