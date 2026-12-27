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
  href: https://artifacts.apis.io/infiuss-health/hosts/infiuss-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infiuss-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/infiuss-health/vendors/infiuss-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infiuss-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/infiuss-health/security/infiuss-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infiuss-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infiuss.com
- group: company
  title: ''
  type: AboutUs
  url: https://infiuss.com/about-us
- group: operate
  title: ''
  type: Contact
  url: https://infiuss.com/contact
- group: company
  title: ''
  type: Careers
  url: https://infiuss.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infiuss.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infiuss.com/legal/terms-and-conditions
- group: other
  title: ''
  type: CaseStudies
  url: https://infiuss.com/case-studies
- group: other
  title: ''
  type: Insights
  url: https://infiuss.com/insights
coverage:
  checked: '2026-12-17'
  detail: No machine‑readable API specification was found on the provider’s site or API host.
  evidence:
  - status: 200
    url: https://infiuss.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Infiuss Health builds AI‑powered digital patient twins that simulate clinical trial protocols using real‑world and historical data. Their platform lets sponsors, CROs and biostatistics teams explore trial scenarios, optimize sample sizes, and reduce enrollment costs by running thousands of virtual patient simulations before any real patient is enrolled. The service emphasizes data privacy, regulatory compliance, and faster decision‑making in drug development.
image: https://infiuss.com/logo.png
layout: provider
modified: '2026-12-17'
name: Infiuss Health
nav: Providers
network: true
overview: Infiuss Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Digital Twin, Clinical Trials, and Software-as-a-Service.
random_paper: 4
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 12.1
      score: 7.1
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Infiuss Health Domain Security
  slug: infiuss-health-domain-security
  summary_line: TLSv1.3
slug: infiuss-health
tags:
- Company
- Health Tech
- Digital Twin
- Clinical Trials
- Software-as-a-Service
website: https://infiuss.com
---
