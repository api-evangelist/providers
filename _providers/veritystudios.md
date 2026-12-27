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
  href: https://artifacts.apis.io/veritystudios/llms/veritystudios-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veritystudios-llms.txt
- group: other
  href: https://artifacts.apis.io/veritystudios/hosts/veritystudios-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veritystudios-hosts.yml
- group: other
  href: https://artifacts.apis.io/veritystudios/vendors/veritystudios-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veritystudios-vendors.yml
- group: auth
  href: https://artifacts.apis.io/veritystudios/security/veritystudios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veritystudios-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.veritystudios.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veritystudios.com/legal
- group: operate
  title: ''
  type: Contact
  url: https://www.veritystudios.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.veritystudios.com/faq
- group: company
  title: ''
  type: Careers
  url: https://www.veritystudios.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/verity-ag/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/veritystudios/
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/veritystudios
coverage:
  checked: '2026-12-24'
  detail: Verity Studios' site (sitemap of work, about, services, technology, faq, careers, legal pages) offers no developer docs, API or SDK; the technology page only lists industry show-control protocols the drones accept (LTC, MIDI, Art-Net timecode), and no OpenAPI/AsyncAPI/GraphQL/MCP contract answered on www.veritystudios.com or api.veritystudios.com.
  evidence:
  - status: 200
    url: https://www.veritystudios.com/
  - status: 200
    url: https://www.veritystudios.com/sitemap.xml
  - status: 200
    url: https://www.veritystudios.com/technology
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Verity Studios (legal entity Verity AG, Binzmühlestrasse 81, Zurich, Switzerland) builds indoor drone show systems for tours, live events and permanent installations. Founded in 2014, its drones (including the Lucie micro drone and the Kedge localization unit) have flown for Cirque du Soleil, Eurovision and global tours by Justin Bieber, Céline Dion, Metallica and Drake. The company publishes no public developer API, documentation or developer portal on its website.
image: https://www.veritystudios.com/assets/grx/Verity_Social_Share.jpg
layout: provider
modified: '2026-12-24'
name: Verity Studios
nav: Providers
network: true
overview: 'Verity Studios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drones, Robotics, Entertainment Technology, and Live Events.


  Verity Studios'' developer surface includes FAQ and 11 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Verity Studios Domain Security
  slug: veritystudios-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: veritystudios
tags:
- Company
- Drones
- Robotics
- Entertainment Technology
- Live Events
- Switzerland
website: https://www.veritystudios.com/
---
