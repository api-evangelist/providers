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
api_count: 1
apis:
- description: Arrive Health provides healthcare navigation and payment solutions.
  name: Arrive Health API
  slug: arrive-health-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/arrive-health/well-known/arrive-health-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arrive-health-clarity-security.txt
- group: company
  title: ''
  type: BlogRSS
  url: https://arrivehealth.com/feed/
- group: agent
  href: https://artifacts.apis.io/arrive-health/well-known/arrive-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arrive-health-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/arrive-health/hosts/arrive-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arrive-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/arrive-health/vendors/arrive-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arrive-health-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arrivehealth.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://arrivehealth.com/price-transparency-patients-providers-need/
- group: company
  title: ''
  type: Newsroom
  url: https://arrivehealth.com/press/global-excellence-awards-2025/
- group: other
  title: ''
  type: Leadership
  url: https://arrivehealth.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/arrive-health/security/arrive-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arrive-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arrive-health/security/arrive-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrive-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arrivehealth.com
- group: other
  href: https://artifacts.apis.io/arrive-health/privacy/arrive-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arrive-health-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.hiive.com/securities/arrive-health-stock
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: Arrive Health works to improve health care decisions for patients and providers by increasing affordability, access, and outcomes while reducing administrative burden. The company, now part of Interra Health, partners with health systems, providers, health plans, PBMs, EHRs, and technology vendors to deliver solutions for providers, care teams, and patients. Their platform offers tools for care navigation, cost transparency, and patient engagement, aiming to clear barriers to care and support better health outcomes across the United States.
image: https://arrivehealth.com/wp-content/uploads/2022/06/Arrive_AllPurpose_1600x900.png
layout: provider
modified: '2026-10-06'
name: Arrive Health
nav: Providers
network: true
overview: 'Arrive Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Engagement, Health Tech, and Interra Health.


  Arrive Health''s developer surface includes pricing and 13 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 12.1
      score: 14.6
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arrive-health/arrive-health-2026-10-11T100350.png
security:
- kind: domain-security
  name: Arrive Health Domain Security
  slug: arrive-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arrive Health Vulnerability Disclosure
  slug: arrive-health-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arrive-health
tags:
- Company
- Healthcare
- Patient Engagement
- Health Tech
- Interra Health
website: https://arrivehealth.com
---
