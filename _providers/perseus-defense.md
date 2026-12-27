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
  title: ''
  type: Leadership
  url: https://www.perseusdefense.com/team
- group: other
  href: https://artifacts.apis.io/perseus-defense/hosts/perseus-defense-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perseus-defense-hosts.yml
- group: auth
  href: https://artifacts.apis.io/perseus-defense/security/perseus-defense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perseus-defense-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perseusdefense.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.perseusdefense.com/newsroom
- group: operate
  title: ''
  type: Contact
  url: https://www.perseusdefense.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perseusdefense/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PerseusDefense
coverage:
  checked: '2026-12-23'
  detail: Perseus Defense builds counter-UAS missile hardware (the Harpe interceptor and Perseus Launcher) and its Framer-hosted site at www.perseusdefense.com carries only home, team, newsroom and contact pages, with no developer docs, no llms.txt, no GitHub org and no API host that answers.
  evidence:
  - status: 200
    url: https://www.perseusdefense.com/
  - status: 200
    url: https://www.perseusdefense.com/sitemap.xml
  - status: 404
    url: https://www.perseusdefense.com/llms.txt
  - status: 404
    url: https://github.com/perseusdefense
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: 'Perseus Defense is a Y Combinator-backed defense hardware company building low-cost counter-UAS systems for the U.S. Department of War and Homeland Security: the Harpe micro-guided missile interceptor and the portable, networked Perseus Launcher for countering Group 1 and Group 2 drone threats. The company publishes a marketing site, team page and newsroom; it does not publish a public API, developer portal, SDK or machine-readable contract.'
image: https://framerusercontent.com/assets/zvNHftwtaCcYkgNTS5L2LGxtxs.png
layout: provider
modified: '2026-12-23'
name: Perseus Defense
nav: Providers
network: true
overview: 'Perseus Defense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Counter-UAS, Drones, and Hardware.


  Perseus Defense''s developer surface includes YouTube channel and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perseus Defense Domain Security
  slug: perseus-defense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perseus-defense
tags:
- Company
- Defense
- Counter-UAS
- Drones
- Hardware
- Aerospace
website: https://www.perseusdefense.com/
---
