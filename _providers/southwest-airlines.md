---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Southwest Airlines internal flight booking API powers the southwest.com website for searching and booking flights. It provides flight availability, pricing, schedules, and air booking shopping cap
  name: Southwest Airlines Flight API
  slug: southwest-flight-api
- description: The Rapid Rewards loyalty program API enables management of points balances, redemption, and tier status for Southwest Airlines frequent fliers.
  name: Southwest Airlines Rapid Rewards API
  slug: southwest-rapid-rewards-api
- description: The Southwest Airlines in-flight network provides a JSON API available at getconnected.southwestwifi.com/current.json while onboard the aircraft. It delivers real-time flight information including spe
  name: Southwest Airlines In-Flight Network API
  slug: southwest-inflight-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/southwest-airlines/rules/southwest-airlines-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/southwest-airlines-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/southwest-airlines/json-ld/southwest-airlines-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/southwest-airlines-context.jsonld
- group: design
  href: https://artifacts.apis.io/southwest-airlines/vocabulary/southwest-airlines-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/southwest-airlines-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://www.southwest.com/security-researchers.txt
- group: auth
  href: https://artifacts.apis.io/southwest-airlines/well-known/southwest-airlines-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/southwest-airlines-security.txt
- group: agent
  href: https://artifacts.apis.io/southwest-airlines/well-known/southwest-airlines-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/southwest-airlines-well-known.yml
- group: other
  href: https://artifacts.apis.io/southwest-airlines/hosts/southwest-airlines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/southwest-airlines-hosts.yml
- group: other
  href: https://artifacts.apis.io/southwest-airlines/vendors/southwest-airlines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/southwest-airlines-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.southwest.com/vacations/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.southwest.com/helpcenter/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.southwest.com/about-southwest/terms-and-conditions/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://www.southwest.com/rapid-rewards/guides/status-tiers-explained/
- group: commercial
  href: https://artifacts.apis.io/southwest-airlines/plans/southwest-airlines-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/southwest-airlines-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/southwest-airlines/rate-limits/southwest-airlines-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/southwest-airlines-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/southwest-airlines/finops/southwest-airlines-finops.yml
  title: ''
  type: FinOps
  url: finops/southwest-airlines-finops.yml
- group: auth
  href: https://artifacts.apis.io/southwest-airlines/security/southwest-airlines-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/southwest-airlines-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/southwest-airlines/security/southwest-airlines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/southwest-airlines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.southwest.com
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.southwest.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SouthwestAir
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/southwest-airlines
- group: other
  title: ''
  type: X
  url: https://twitter.com/SouthwestAir
- group: other
  title: ''
  type: Open Source
  url: https://github.com/SouthwestAir/.github
coverage:
  checked: '2026-12-11'
  detail: The main website renders a JavaScript shell and provides no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.southwest.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-21'
description: Southwest Airlines is one of the world's most profitable airlines and the largest domestic air carrier in the United States by number of passengers. The company provides scheduled air transportation across the United States and near‑international markets, known for its low fares, no baggage fees policy, and strong customer service. Southwest Airlines operates a point‑to‑point network, offering frequent flights between major and regional airports, and supports a robust loyalty program. Headquartered in Dallas, Texas, the airline emphasizes operational efficiency, quick turn‑around times, and a culture focused on employee empowerment and customer satisfaction, serving millions of travelers each year.
examples:
- key_count: 10
  name: Southwest Airlines Flight Example
  slug: southwest-airlines-flight-example
- key_count: 7
  name: Southwest Airlines Reservation Example
  slug: southwest-airlines-reservation-example
finops:
- has_sources: true
  method: generated
  name: Southwest Airlines Finops
  primary_unit: ''
  service_category: Travel & Distribution
  slug: southwest-airlines-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/southwest-airlines.png
json_schemas:
- name: Southwest Airlines Flight
  property_count: 12
  slug: southwest-airlines-flight
- name: Southwest Airlines Reservation
  property_count: 7
  slug: southwest-airlines-reservation
json_structures:
- name: Southwest Airlines Flight Structure
  property_count: 0
  slug: southwest-airlines-flight-structure
jsonld:
- class_count: 8
  name: Southwest Airlines Context
  property_count: 16
  slug: southwest-airlines-context
layout: provider
modified: '2026-05-02'
name: Southwest Airlines
nav: Providers
network: true
overview: 'Southwest Airlines is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Airlines, Aviation, Travel, and Low Cost.


  The Southwest Airlines catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Southwest Airlines'' developer surface includes support, documentation, and 21 more developer resources.'
plans:
- name: Southwest Airlines Plans Pricing
  plan_count: 1
  slug: southwest-airlines-plans-pricing
press:
- date: ''
  title: Southwest Airlines has banned robots from flights, a policy ...
  url: https://www.facebook.com/KING5News/posts/southwest-airlines-has-banned-robots-from-flights-a-policy-change-that-came-afte/1452439983594853/
- date: ''
  title: Southwest Airlines Co. News and Press Releases
  url: https://www.prnewswire.com/news/southwest-airlines-co./
- date: ''
  title: Southwest Airlines recently changed their baggage policy ...
  url: https://www.facebook.com/Fox32Chicago/posts/southwest-airlines-recently-changed-their-baggage-policy-after-a-passenger-at-da/1449339787239217/
- date: ''
  title: Southwest Airlines Transforms Customer Experience with ...
  url: https://aws.amazon.com/video/watch/6d31bc3cfa4/
- date: ''
  title: Southwest uses AI to modernize management software
  url: https://www.pwc.com/us/en/library/case-studies/southwest-ai-software-update.html
random_paper: 34
rate_limits:
- limit_count: 1
  name: Southwest Airlines Rate Limits
  slug: southwest-airlines-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Southwest Airlines — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: southwest-airlines-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 25.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.49
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.3
    catalog_earned_first_party: 0.0
    catalog_gap: 52.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 31.7
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/southwest-airlines/southwest-airlines-2026-06-20T194230.png
security:
- kind: domain-security
  name: Southwest Airlines Domain Security
  slug: southwest-airlines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Southwest Airlines Vulnerability Disclosure
  slug: southwest-airlines-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: southwest-airlines
tags:
- Fortune 500
- Airlines
- Aviation
- Travel
- Low Cost
- Customer Service
- Loyalty
website: https://www.southwest.com
---
