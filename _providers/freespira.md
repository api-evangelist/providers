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
  href: https://artifacts.apis.io/freespira/security/freespira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freespira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freespira.com/
- group: company
  title: ''
  type: Blog
  url: https://freespira.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freespira.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://freespira.com/faq/
- group: other
  href: https://artifacts.apis.io/freespira/privacy/freespira-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freespira-privacy-policy.yml
created: '2026-07-17'
description: Freespira is a digital therapeutics company that provides an FDA-cleared, at-home, medication-free treatment for panic disorder and PTSD symptoms. The program pairs a compact breathing sensor with a tablet app that gives patients real-time feedback while they retrain their breathing across two 17-minute daily sessions over a 28-day course, supported by weekly check-ins with Care Specialists. Freespira is sold through health plans, employers, provider organizations, and veterans programs rather than as a public developer platform. It was surfaced as a portfolio company of Lightspeed Venture Partners and added to the API Evangelist network. No public API, developer portal, or machine-readable API specification was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freespira.png
layout: provider
modified: '2026-07-19'
name: Freespira
nav: Providers
network: true
overview: 'Freespira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Therapeutics, and Mental Health.


  Freespira''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freespira/freespira-2026-07-25T215143.png
security:
- kind: domain-security
  name: Freespira Domain Security
  slug: freespira-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: freespira
tags:
- Company
- Health
- Healthcare
- Digital Therapeutics
- Mental Health
- Medical Devices
- PTSD
- Anxiety
website: https://freespira.com/
---
