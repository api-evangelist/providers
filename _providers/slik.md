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
  href: https://artifacts.apis.io/slik/security/slik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slik-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.slikpro.com/en/home-en
- group: company
  title: ''
  type: Blog
  url: https://blog.slikpro.com
- group: operate
  title: ''
  type: Support
  url: mailto:sales@slikpro.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slikpro.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slikpro.com/en/privacy-policy
created: '2026-07-17'
description: Slik is a Latin American employee experience (PX) platform that helps organizations measure, analyze, and activate employee engagement in real time. Its Engagement module runs collaborator-journey surveys with real-time reporting, AI-prioritized improvement opportunities, people analytics and prediction, and leader action plans across the selection, onboarding, climate, and wellbeing touchpoints; its Performance module tracks cascading OKRs and continuous feedback outside annual review cycles. Slik distributes surveys and reaches employees through messaging channels including Slack, Google, Microsoft Teams, Workplace, and WhatsApp. Founded in Buenos Aires, Argentina and backed by 500 Global/500 Latam, AVP Ventures, and Vulcano Fund, the platform serves large enterprises such as Burger King, AXA, DHL, Starbucks, and Dole. Slik does not publish a public developer API, developer portal, or API documentation; this profile captures the company identity and probed domain-security
  posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/slik.png
layout: provider
modified: '2026-07-21'
name: Slik
nav: Providers
network: true
overview: 'Slik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Experience, Employee Engagement, Human Resources, and People Analytics.


  Slik''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 18.8
      score: 3.3
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/slik/slik-2026-09-02T155843.png
security:
- kind: domain-security
  name: Slik Domain Security
  slug: slik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slik
tags:
- Company
- Employee Experience
- Employee Engagement
- Human Resources
- People Analytics
- Surveys
- Performance Management
- OKRs
- Employee Wellbeing
- Software-as-a-Service
- Latin America
website: https://www.slikpro.com/en/home-en
---
