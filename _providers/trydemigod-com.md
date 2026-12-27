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
  href: https://artifacts.apis.io/trydemigod-com/llms/trydemigod-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trydemigod-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/trydemigod-com/well-known/trydemigod-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trydemigod-com-security.txt
- group: agent
  href: https://artifacts.apis.io/trydemigod-com/well-known/trydemigod-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trydemigod-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trydemigod-com/hosts/trydemigod-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trydemigod-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trydemigod-com/vendors/trydemigod-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trydemigod-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.trydemigod.com/hardware/guides/community
- group: auth
  href: https://artifacts.apis.io/trydemigod-com/security/trydemigod-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trydemigod-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trydemigod.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trydemigod.com/legal
- group: operate
  title: ''
  type: Contact
  url: https://www.trydemigod.com/contact
coverage:
  checked: '2026-11-27'
  detail: No public API is documented; the site provides a hiring marketplace without developer access.
  evidence:
  - status: 200
    url: https://trydemigod.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Demigod is a San Francisco‑based hiring platform that connects job candidates with early‑stage startups. It offers free introductions and charges a 10 % fee on the first‑year base salary when a hire starts. The service emphasizes transparency, allowing candidates to see role details and contact the hiring team directly via email. Demigod’s marketplace lists roles from companies such as Harvey, Lambda, OpenAI, Decagon, Vapi, Coderabbit, Mercor, and Kastle, providing a curated selection of opportunities for engineers and product professionals. The platform operates on a pay‑upon‑success model, ensuring no upfront costs for candidates or employers.
image: https://www.trydemigod.com/og.png
layout: provider
modified: '2026-11-27'
name: Demigod
nav: Providers
network: true
overview: 'Demigod is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hiring, Marketplace, Startups, San Francisco, and Recruiting.


  Demigod''s developer surface includes documentation and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 11.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Demigod Domain Security
  slug: trydemigod-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trydemigod-com
tags:
- Hiring
- Marketplace
- Startups
- San Francisco
- Recruiting
website: https://www.trydemigod.com/
---
