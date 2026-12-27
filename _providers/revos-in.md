---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Lets EV platforms, rental apps, fleet operators and 2W/3W OEMs add real-time Bolt.Earth charger discovery to their own apps: nearby chargers filtered by vehicle type and connector, real-time availabil'
  name: Bolt.Earth Discovery API
  slug: bolt-earth-discovery-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/revos-in/plans/revos-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revos-in-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://bolt.earth/bug-bounty
- group: auth
  href: https://artifacts.apis.io/revos-in/security/revos-in-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/revos-in-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/revos-in/conformance/revos-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revos-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/revos-in/llms/revos-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revos-in-llms.txt
- group: other
  href: https://artifacts.apis.io/revos-in/hosts/revos-in-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revos-in-hosts.yml
- group: build
  href: https://artifacts.apis.io/revos-in/integrations/revos-in-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/revos-in-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/revos-in/vendors/revos-in-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revos-in-vendors.yml
- group: build
  href: https://artifacts.apis.io/revos-in/packages/revos-in-packages.yml
  title: ''
  type: SDKs
  url: packages/revos-in-packages.yml
- group: build
  href: https://artifacts.apis.io/revos-in/packages/revos-in-packages.yml
  title: ''
  type: Packages
  url: packages/revos-in-packages.yml
- group: company
  title: ''
  type: Website
  url: https://bolt.earth
- group: auth
  href: https://artifacts.apis.io/revos-in/security/revos-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revos-in-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BOLT-EARTH
- group: company
  title: ''
  type: Blog
  url: https://bolt.earth/blog
- group: operate
  title: ''
  type: Support
  url: https://bolt.earth/faq
- group: operate
  title: ''
  type: ContactUs
  url: https://bolt.earth/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://bolt.earth/choose-your-plan
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bolt.earth/general-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bolt.earth/privacy-policy
- group: operate
  title: ''
  type: PressReleases
  url: https://bolt.earth/press-releases
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bolt.earth/privacy-policy
created: '2026-12-23'
description: Bolt.Earth (formerly REVOS; overseas entity Revos AutoTech Pte Ltd, Singapore) is a Bengaluru-based EV charging company running a peer-to-peer, distributed charging network for 2, 3 and 4-wheeler EVs in India. It sells chargers, a Charger Management System for hosts, the Bolt.Earth charging app, a Discovery API that lets EV platforms, rental apps, fleet operators and OEMs show real-time charger availability and booking links inside their own apps, and whitelisted iOS, Android and React Native UI SDKs for embedding charger booking and wallet flows. Backed by Union Square Ventures.
image: https://media.bolt.earth/images/logo-horizontal.svg
layout: provider
modified: '2026-12-23'
name: Bolt.Earth
nav: Providers
network: true
overview: 'Bolt.Earth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EV Charging, Electric Vehicles, Charging Network, and Mobility.


  Bolt.Earth''s developer surface includes engineering blog, support, pricing, and 18 more developer resources.'
plans:
- name: Bolt.Earth Plans Pricing
  plan_count: 3
  slug: revos-in-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Bolt.Earth Rate Limits
  slug: revos-in-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 13.2
      score: 26.2
      weight: 0.15
    base: 25.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bolt.Earth Domain Security
  slug: revos-in-domain-security
  summary_line: DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bolt.Earth Vulnerability Disclosure
  slug: revos-in-vulnerability-disclosure
  summary_line: contact published
slug: revos-in
tags:
- Company
- EV Charging
- Electric Vehicles
- Charging Network
- Mobility
- Energy
- India
- SDK
website: https://bolt.earth
---
