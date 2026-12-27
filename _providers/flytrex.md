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
  type: Blog
  url: https://www.flytrex.com/blog/
- group: auth
  href: https://artifacts.apis.io/flytrex/security/flytrex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flytrex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flytrex.com/
- group: operate
  title: ''
  type: Support
  url: https://www.flytrex.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flytrex.com/legal/informational-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flytrex.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://partners.flytrex.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Flytrex
- group: company
  title: ''
  type: Press
  url: https://www.flytrex.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.flytrex.com/careers
- group: design
  href: https://artifacts.apis.io/flytrex/lifecycle/flytrex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flytrex-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/flytrex/llms/flytrex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flytrex-llms.txt
- group: commercial
  href: https://artifacts.apis.io/flytrex/terms/flytrex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flytrex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flytrex/privacy/flytrex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flytrex-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/flytrex/data-license/flytrex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flytrex-data-license.yml
coverage:
  checked: '2026-08-16'
  detail: Flytrex's only public developer program, the OAuth2 Flytrex Live API at x.flytrex.com, has been decommissioned to the point that the host has no DNS record at all, and the current site offers merchants a sign-in portal and a contact form in its place with no API mentioned anywhere.
  evidence:
  - status: 0
    url: http://x.flytrex.com/developers/live-api/
  - status: 0
    url: https://api.flytrex.com/openapi.json
  - status: 404
    url: https://www.flytrex.com/.well-known/agent-card.json
  - status: 404
    url: https://www.flytrex.com/llms.txt
  - status: 200
    url: https://www.flytrex.com/merchants
  reason: no-developer-program
  state: none
created: '2026-08-16'
description: Flytrex is an autonomous drone delivery operator headquartered in Tel Aviv, Israel, with US operations centered on the Dallas-Fort Worth metroplex and North Carolina. The company runs an end-to-end backyard delivery service that flies food and small goods from partner restaurants and retailers to consumer homes in roughly five minutes, operating its own Sky-series multirotor aircraft, ground docks, and a remote-operations control center. Flytrex sells to consumers through its own iOS and Android ordering apps and to merchants through a partner portal, and routes demand from third-party marketplaces including DoorDash and Uber Eats. It does not currently publish a public developer program, API reference, or machine-readable specification.
image: https://www.flytrex.com/og-image.png
layout: provider
modified: '2026-10-06'
name: Flytrex
nav: Providers
network: true
overview: 'Flytrex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drone Delivery, Last Mile Delivery, Logistics, and Autonomous Systems.


  Flytrex''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 11.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flytrex/flytrex-2026-09-02T145535.png
security:
- kind: domain-security
  name: Flytrex Domain Security
  slug: flytrex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flytrex
tags:
- Company
- Drone Delivery
- Last Mile Delivery
- Logistics
- Autonomous Systems
- UAV
- Aviation
- Food Delivery
website: https://www.flytrex.com/
---
