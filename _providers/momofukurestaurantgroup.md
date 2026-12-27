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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Momofuku shop services
  name: Momofuku Shop API
  slug: momofuku-shop-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/momofukurestaurantgroup/llms/momofukurestaurantgroup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/momofukurestaurantgroup-llms.txt
- group: agent
  href: https://artifacts.apis.io/momofukurestaurantgroup/well-known/momofukurestaurantgroup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/momofukurestaurantgroup-well-known.yml
- group: other
  href: https://artifacts.apis.io/momofukurestaurantgroup/hosts/momofukurestaurantgroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/momofukurestaurantgroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/momofukurestaurantgroup/vendors/momofukurestaurantgroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/momofukurestaurantgroup-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.momofuku.com/
- group: auth
  href: https://artifacts.apis.io/momofukurestaurantgroup/security/momofukurestaurantgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momofukurestaurantgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.momofuku.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.momofuku.com/pages/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.momofuku.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.momofuku.com/pages/terms-of-usage
- group: company
  title: ''
  type: Careers
  url: https://www.momofuku.com/pages/career
- group: operate
  title: ''
  type: Contact
  url: https://www.momofuku.com/pages/contact-us
created: '2026-12-16'
description: Momofuku is a celebrated restaurant group founded by chef David Chang in 2004, known for innovative Asian‑American cuisine and a portfolio of iconic eateries such as Momofuku Noodle Bar, Ssäm Bar, and Momofuku Ko. The brand operates locations across the United States, offering dining, catering, retail products, and a subscription of culinary experiences. It maintains a public website with menus, reservations, career information, and corporate details.
image: https://www.datocms-assets.com/146637/1737042493-948468d4eb39f3277e71377df6b8384c.png?auto=compress%2Cformat
layout: provider
modified: '2026-12-16'
name: Momofuku
nav: Providers
network: true
overview: 'Momofuku is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Gift Cards, and Private Events.


  Momofuku''s developer surface includes documentation and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 19.5
      score: 10.6
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Momofuku Domain Security
  slug: momofukurestaurantgroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: momofukurestaurantgroup
tags:
- Restaurant
- Gift Cards
- Private Events
website: https://www.momofuku.com
---
