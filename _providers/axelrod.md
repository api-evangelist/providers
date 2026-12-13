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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/axelrod/llms/axelrod-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axelrod-llms.txt
- group: agent
  href: https://artifacts.apis.io/axelrod/well-known/axelrod-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axelrod-well-known.yml
- group: other
  href: https://artifacts.apis.io/axelrod/hosts/axelrod-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axelrod-hosts.yml
- group: other
  href: https://artifacts.apis.io/axelrod/vendors/axelrod-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axelrod-vendors.yml
- group: auth
  href: https://artifacts.apis.io/axelrod/security/axelrod-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axelrod-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axelrod.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/axelrod-labs/
- group: company
  title: ''
  type: Blog
  url: https://axelrod.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://axelrod.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://axelrod.com/privacy
coverage:
  checked: '2026-12-08'
  detail: OpenAPI spec at https://api.axelrod.live/openapi.json describes an 'Open Property API' unrelated to Axelrod, indicating Axelrod does not own a public API.
  evidence:
  - status: 200
    url: https://api.axelrod.live/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: Axelrod is a Y Combinator (Summer 2026) startup building an autonomous operating layer for boutique, independent, and luxury hotels and resorts. Its software runs daily front-of-house and back-of-house operations, coordinating arrivals, rooms, rates, access, maintenance, supplies, and owner reporting inside the systems and teams a property already has in place, integrating with existing PMS, channel, pricing, and accounting platforms rather than requiring net-new tooling. Founded by Adrian Stoica and Saman Sayahpour, the company markets itself as "boutique hotels that run themselves" and reports being live across four continents with Michelin Key awarded and Marriott Luxury Collection properties. Axelrod does not currently publish a public API, developer portal, or documentation; this profile is maintained in the API Evangelist network as an enrichment lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axelrod.png
layout: provider
modified: '2026-07-18'
name: Axelrod
nav: Providers
network: true
overview: 'Axelrod is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Travel, and Artificial Intelligence.


  Axelrod''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axelrod/axelrod-2026-07-25T202032.png
security:
- kind: domain-security
  name: Axelrod Domain Security
  slug: axelrod-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: axelrod
tags:
- Company
- Hospitality
- Hotels
- Travel
- Artificial Intelligence
- Property Management
- Y Combinator
website: https://axelrod.com/
---
