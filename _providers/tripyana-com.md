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
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tripyana-com/llms/tripyana-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tripyana-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tripyana-com/a2a/tripyana-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tripyana-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/tripyana-com/hosts/tripyana-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tripyana-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tripyana-com/security/tripyana-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripyana-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tripyana.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tripyana.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tripyana.com/terms
- group: company
  title: ''
  type: Blog
  url: https://tripyana.com/blog
coverage:
  checked: '2026-11-27'
  detail: Tripyana provides a booking platform but does not publish any developer API or documentation.
  evidence:
  - status: 200
    url: https://tripyana.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Tripyana provides premium chauffeur and private transfer services across London, the UK, and international destinations such as Paris, Istanbul, and Bosnia. Customers can book airport transfers, VIP meet‑and‑greet, private sightseeing tours, and full‑day chauffeur hires via an online booking platform. The service offers a fleet of luxury vehicles including Mercedes E‑Class, V‑Class, S‑Class, and Range Rover, with options for families, business travelers, and special events. Payments can be made by cash or card, and corporate invoices are available. Tripyana emphasizes personalized service, multilingual support, and transparent fixed‑price pricing.
image: https://tripyana.com/wp-content/uploads/2026/08/tripyana-booking-share-driver.jpg
layout: provider
modified: '2026-11-27'
name: Tripyana
nav: Providers
network: true
overview: 'Tripyana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Chauffeur, Transportation, Luxury, and Travel.


  Tripyana''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tripyana Domain Security
  slug: tripyana-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tripyana-com
tags:
- Company
- Chauffeur
- Transportation
- Luxury
- Travel
website: https://tripyana.com/
---
