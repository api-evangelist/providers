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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/taklo-nl/llms/taklo-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taklo-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/taklo-nl/well-known/taklo-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taklo-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/taklo-nl/hosts/taklo-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taklo-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/taklo-nl/vendors/taklo-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taklo-nl-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://taklo.nl/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taklo.nl/privacybeleid
- group: start
  title: ''
  type: Login
  url: https://taklo.nl/login
- group: company
  title: ''
  type: Blog
  url: https://taklo.nl/blog
- group: auth
  href: https://artifacts.apis.io/taklo-nl/security/taklo-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taklo-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taklo.nl/
coverage:
  checked: '2026-11-26'
  detail: Taklo.nl provides telephony services but offers no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://taklo.nl/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Taklo provides telephone, quotation, and administration services for businesses, handling inbound calls, managing offers, and taking over administrative tasks. Their solution, branded as Evi, answers calls on behalf of clients, converts conversations into work, and offers plans starting at €79 per month with phone service included, plus a 14‑day free trial.
image: https://taklo.nl/opengraph-image-pwu6ef?43f86e8a53e45ba1
layout: provider
modified: '2026-11-26'
name: Taklo
nav: Providers
network: true
overview: 'Taklo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telephony, Software-as-a-Service, Business Services, and Netherlands.


  Taklo''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 15.1
      score: 12.8
      weight: 0.15
    base: 11.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 10.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Taklo Domain Security
  slug: taklo-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: taklo-nl
tags:
- Company
- Telephony
- Software-as-a-Service
- Business Services
- Netherlands
website: https://taklo.nl/
---
