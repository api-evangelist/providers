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
- group: auth
  href: https://artifacts.apis.io/teamworks/security/teamworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamworks.com/
- group: company
  title: ''
  type: Blog
  url: https://teamworks.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.teamworks.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teamworksapp.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teamworks.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teamworks.com/legal-contents/
- group: other
  href: https://artifacts.apis.io/teamworks/privacy/teamworks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teamworks-privacy-policy.yml
created: '2026-07-17'
description: 'Teamworks is a sports technology company that builds "The Operating System for Sports" — an integrated software platform used by elite collegiate, professional, and national-team organizations to digitize the athlete lifecycle and consolidate their technology stack. The platform spans four product areas: Personnel (roster management, recruiting, scouting, player evaluation), Performance (strength & conditioning, nutrition, and a sports EMR / athlete-management system), Coaching (sport-specific game preparation and strategy for football, baseball, and hockey), and Operations (Hub communication, compliance, academics, inventory, camps, and influencer management), plus Wallet for athlete payments and Teamworks Intelligence for predictive analytics. Teamworks is a General Catalyst portfolio company. As of this profile the company exposes customer-facing SaaS products and a public status page but publishes no public developer API, OpenAPI specification, developer portal, or client
  SDKs.'
image: https://teamworks.com/wp-content/uploads/Home.png
layout: provider
modified: '2026-07-21'
name: Teamworks
nav: Providers
network: true
overview: 'Teamworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Sports Technology, Athlete Management, and Performance.


  Teamworks'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.51
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/teamworks/teamworks-2026-09-02T162655.png
security:
- kind: domain-security
  name: Teamworks Domain Security
  slug: teamworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teamworks
tags:
- Company
- Sports
- Sports Technology
- Athlete Management
- Performance
- Compliance
- Software-as-a-Service
website: https://teamworks.com/
---
