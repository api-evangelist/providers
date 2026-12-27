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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hazel.co/
- group: other
  href: https://artifacts.apis.io/hazelhealthinc/hosts/hazelhealthinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hazelhealthinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/hazelhealthinc/vendors/hazelhealthinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hazelhealthinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hazel.co/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hazel.co/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.hazel.co/news
- group: start
  title: ''
  type: GettingStarted
  url: https://hazel.co/get-started
- group: auth
  href: https://artifacts.apis.io/hazelhealthinc/security/hazelhealthinc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hazelhealthinc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hazelhealthinc/security/hazelhealthinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hazelhealthinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hazel.co
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.hazel.co
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hazelhealthinc is a health technology company focused on providing integrated digital health solutions. It offers a platform that connects patients, providers, and payers to streamline care coordination, data exchange, and health analytics. The company aims to improve outcomes through real-time health data integration, telehealth services, and personalized care pathways, supporting both clinical and administrative workflows across the healthcare ecosystem.
image: https://cdn.prod.website-files.com/6726adae0a7647e5cdcb00e3/68474e66e54ff774a3c054b2_hazel-og.jpg
layout: provider
modified: '2026-12-03'
name: Hazelhealthinc
nav: Providers
network: true
overview: 'Hazelhealthinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Telehealth, K-12, and Education.


  Hazelhealthinc''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 13.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hazelhealthinc/hazelhealthinc-2026-12-08T214011.png
security:
- kind: domain-security
  name: Hazelhealthinc Domain Security
  slug: hazelhealthinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hazelhealthinc Trust Center
  slug: hazelhealthinc-trust-center
  summary_line: SOC 2
slug: hazelhealthinc
tags:
- Company
- Health Tech
- Telehealth
- K-12
- Education
website: https://www.hazel.co
---
