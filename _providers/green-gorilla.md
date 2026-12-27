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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides environmental and wildlife data APIs (no documentation discovered).
  name: Green Gorilla API
  slug: green-gorilla-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/green-gorilla/well-known/green-gorilla-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/green-gorilla-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ilovegreengorilla.com/tos/
- group: start
  title: ''
  type: SignUp
  url: https://ilovegreengorilla.com/sign-up-sms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ilovegreengorilla.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://ilovegreengorilla.com/media/press/
- group: company
  title: ''
  type: Blog
  url: https://ilovegreengorilla.com/blog/election-fatigue/
- group: other
  href: https://artifacts.apis.io/green-gorilla/hosts/green-gorilla-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/green-gorilla-hosts.yml
- group: other
  href: https://artifacts.apis.io/green-gorilla/vendors/green-gorilla-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/green-gorilla-vendors.yml
- group: auth
  href: https://artifacts.apis.io/green-gorilla/security/green-gorilla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/green-gorilla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ilovegreengorilla.com
coverage:
  checked: '2026-12-18'
  detail: OpenAPI spec endpoint https://api.ilovegreengorilla.com/openapi.json is unreachable, and no documentation host is identified.
  evidence:
  - status: unreachable
    url: https://api.ilovegreengorilla.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Green Gorilla is a technology company focused on sustainable solutions for wildlife conservation. It provides APIs that enable developers to integrate real-time environmental data, animal tracking information, and conservation project metrics into applications. The platform aims to empower NGOs, researchers, and developers with accessible data to support green initiatives and promote biodiversity worldwide.
image: https://ilovegreengorilla.com/wp-content/images/certified-organic-pure-cbd-oil-cat-510x458.jpg
layout: provider
modified: '2026-12-02'
name: Green Gorilla
nav: Providers
network: true
overview: 'Green Gorilla is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conservation, Wildlife, Data, and Sustainability.


  Green Gorilla''s developer surface includes signup flow, engineering blog, and 8 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/green-gorilla/green-gorilla-2026-12-08T213220.png
security:
- kind: domain-security
  name: Green Gorilla Domain Security
  slug: green-gorilla-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: green-gorilla
tags:
- Company
- Conservation
- Wildlife
- Data
- Sustainability
website: https://ilovegreengorilla.com
---
