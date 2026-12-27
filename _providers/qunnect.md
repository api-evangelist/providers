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
- group: company
  title: ''
  type: Website
  url: https://www.qunnect.inc/
- group: other
  title: ''
  type: Products
  url: https://www.qunnect.inc/products
- group: company
  title: ''
  type: Blog
  url: https://www.qunnect.inc/blog
- group: operate
  title: ''
  type: Support
  url: https://www.qunnect.inc/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qunnect.inc/files/privacy-policy.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Qunnect
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qunnectinc
- group: auth
  href: https://artifacts.apis.io/qunnect/security/qunnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qunnect-domain-security.yml
- group: other
  href: https://artifacts.apis.io/qunnect/privacy/qunnect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qunnect-privacy-policy.yml
coverage:
  checked: '2026-08-26'
  detail: Qunnect sells physical quantum-networking hardware — the Qu-Source entangled photon-pair generator, the Qu-Mem quantum memory and the rack-mounted Carina suite — and its five-page marketing site (Home, How it Works, Products, Blog, Contact) has no developer, docs, or API section at all; the software that orchestrates Carina across a live network is Cisco's quantum networking stack, not a Qunnect-published interface.
  evidence:
  - status: 200
    url: https://www.qunnect.inc/
  - status: 200
    url: https://www.qunnect.inc/carina
  - status: 404
    url: https://www.qunnect.inc/openapi.json
  - status: 404
    url: https://api.qunnect.inc/
  - status: 404
    url: https://developer.qunnect.inc/
  - status: 404
    url: https://docs.qunnect.inc/
  - status: 404
    url: https://www.qunnect.inc/llms.txt
  - status: 404
    url: https://www.qunnect.inc/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/Qunnect/repos
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Qunnect Inc. is a quantum networking hardware company headquartered at the Brooklyn Navy Yard in New York, founded in 2017 by Mehdi Namazi and Mael Flament and led by CEO Noel Goddard. Qunnect builds room-temperature, rack-mountable devices that turn existing telecommunications fiber into scalable quantum networks without cryogenics or vacuum systems: the Qu-Source polarization-entangled photon-pair generator, the Qu-Mem atom-based quantum memory, and the turnkey Carina product suite, which combines entangled photon generation, single-photon counting detection and adaptive polarization compensation in a single rack unit for fiber spans up to 100 km. Carina deployments include New York City, Berlin, Montana State University and the ABQ-Net network in New Mexico. Qunnect is backed by Airbus Ventures, Cisco Investments and Quantonation. The company sells physical quantum networking hardware to research, defense and telecommunications customers and publishes no public API, SDK,
  or developer program.'
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/company/qunnect.png
layout: provider
modified: '2026-08-26'
name: Qunnect
nav: Providers
network: true
overview: 'Qunnect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quantum Networking, Quantum Computing, Hardware, and Telecommunications.


  Qunnect''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 20.4
      score: 5.1
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.11
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qunnect/qunnect-2026-09-02T152716.png
security:
- kind: domain-security
  name: Qunnect Domain Security
  slug: qunnect-domain-security
  summary_line: TLSv1.3 · HSTS
slug: qunnect
tags:
- Company
- Quantum Networking
- Quantum Computing
- Hardware
- Telecommunications
- Photonics
- Networking
- Deep Tech
website: https://www.qunnect.inc/
---
