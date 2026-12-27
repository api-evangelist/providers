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
  href: https://artifacts.apis.io/paladin/security/paladin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paladin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinpaladin.com/
- group: company
  title: ''
  type: Blog
  url: https://www.joinpaladin.com/pro-bono-blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinpaladin.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.notion.so/Paladin-Privacy-Policy-3de5306088204bf5aed6700efda81dd3
- group: operate
  title: ''
  type: Support
  url: https://www.joinpaladin.com/contact/
- group: start
  title: ''
  type: Login
  url: https://app.joinpaladin.com/account/login/
- group: start
  title: ''
  type: SignUp
  url: https://www.joinpaladin.com/request-demo/
- group: commercial
  href: https://artifacts.apis.io/paladin/terms/paladin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paladin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paladin/eligibility/paladin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paladin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/paladin/data-license/paladin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paladin-data-license.yml
created: '2026-07-17'
description: Paladin is a legal technology company whose software platform connects the pro bono community and empowers legal teams to run pro bono programs more efficiently. The platform provides centralized program management dashboards, volunteer matching that connects attorneys to pro bono opportunities based on interest and expertise, and impact measurement that visualizes and reports on program outcomes across a nationwide network of legal services organizations, law firms, in-house legal teams, law schools, and bar associations. Customers include Clifford Chance, Dentons, Holland & Knight, and Wilson Sonsini. Paladin is a Techstars portfolio company. It exposes a customer-facing web application at app.joinpaladin.com but does not publish a public developer API, OpenAPI specification, SDKs, or developer documentation at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paladin.png
layout: provider
modified: '2026-07-20'
name: Paladin
nav: Providers
network: true
overview: 'Paladin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Pro Bono, and Legal Services.


  Paladin''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paladin/paladin-2026-08-07T191312.png
security:
- kind: domain-security
  name: Paladin Domain Security
  slug: paladin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: paladin
tags:
- Company
- Legal
- Legal Tech
- Pro Bono
- Legal Services
- Volunteer Management
- Program Management
- Compliance
website: https://joinpaladin.com/
---
