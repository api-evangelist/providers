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
- group: other
  href: https://artifacts.apis.io/amgeneral/hosts/amgeneral-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amgeneral-hosts.yml
- group: auth
  href: https://artifacts.apis.io/amgeneral/security/amgeneral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amgeneral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amgeneral.com/
- group: operate
  title: ''
  type: Support
  url: https://www.amgeneral.com/contact-us/
- group: company
  title: ''
  type: News
  url: https://www.amgeneral.com/news-media/
- group: company
  title: ''
  type: Careers
  url: https://www.amgeneral.com/careers/
- group: other
  title: ''
  type: Leadership
  url: https://www.amgeneral.com/who-we-are/leadership-team/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amgeneral.com/home/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amgeneral.com/home/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/am-general/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/AMGeneral_LLC
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AMGeneral_LLC
created: '2026-12-09'
description: 'AM General (AM General LLC) is a US automotive manufacturer that builds military and commercial vehicles, best known as the maker of the Humvee. Its site describes tactical vehicles and chassis, XCK enhanced tactical kits and technology, the JLTV A2, training and services, and parts ordering for defense customers. The company does not publish a public developer portal or API documentation. It was surfaced via the API Evangelist harvest backlog (source: secondary-market-caplight).'
image: https://www.amgeneral.com/wp-content/uploads/2020/01/amg-fb-share-1.jpg
layout: provider
modified: '2026-12-09'
name: AM General
nav: Providers
network: true
overview: 'AM General is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Defense, Manufacturing, and Military Vehicles.


  AM General''s developer surface includes support, product news, YouTube channel, and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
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
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AM General Domain Security
  slug: amgeneral-domain-security
  summary_line: TLSv1.3 · DMARC
slug: amgeneral
tags:
- Company
- Automotive
- Defense
- Manufacturing
- Military Vehicles
- Commercial Vehicles
website: https://www.amgeneral.com/
---
