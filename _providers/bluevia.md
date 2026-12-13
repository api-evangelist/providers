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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Bluevia provides wholesale FTTH access services; no public developer API is documented.
  name: Bluevia API
  slug: bluevia-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bluevia/hosts/bluevia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluevia-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluevia.es/aviso-legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluevia.es/privacy-policies/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bluevia.es/news/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.bluevia.es/
- group: auth
  href: https://artifacts.apis.io/bluevia/security/bluevia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluevia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluevia.es
coverage:
  checked: '2026-12-11'
  detail: Bluevia offers wholesale FTTH services but provides no public developer API.
  evidence:
  - status: 0
    url: https://api.bluevia.es/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-10'
description: Bluevia is a Spanish network operator offering wholesale FTTH access services. Owned by Telefónica Filiales, Telefónica Infra and investment funds Vauban and Crédit Agricole, Bluevia aims to be a benchmark technological partner driving digital development in less densely populated municipalities across Spain. The company connects every corner of the country with fibre, providing high‑speed internet to urban, coastal and rural areas alike, and participates in technology fairs such as ACUTEL and AOTEC to showcase its services.
image: https://www.bluevia.es/wp-content/uploads/2026/11/Cudillero-scaled.jpg
layout: provider
modified: '2026-12-10'
name: Bluevia
nav: Providers
network: true
overview: 'Bluevia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, FTTH, Infrastructure, and Spain.


  Bluevia''s developer surface includes documentation and 6 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 20.4
      score: 6.7
      weight: 0.15
    base: 11.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bluevia Domain Security
  slug: bluevia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bluevia
tags:
- Company
- Telecommunications
- FTTH
- Infrastructure
- Spain
website: https://www.bluevia.es
---
