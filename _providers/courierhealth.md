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
- group: company
  title: ''
  type: Website
  url: https://www.courierhealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.courierhealth.com/resources
- group: start
  title: ''
  type: Login
  url: https://app.courierhealth.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.courierhealth.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.courierhealth.com
- group: design
  href: https://artifacts.apis.io/courierhealth/conformance/courierhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/courierhealth-conformance.yml
- group: auth
  href: https://artifacts.apis.io/courierhealth/security/courierhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/courierhealth-domain-security.yml
- group: other
  href: https://artifacts.apis.io/courierhealth/privacy/courierhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/courierhealth-privacy-policy.yml
created: '2026-07-17'
description: Courier Health is the patient experience platform for life sciences and biopharma. It gives pharmaceutical patient services, market access, and field reimbursement teams a single command center to manage the patient journey from prescription through long-term treatment adherence, using AI-generated patient summaries, workflow automation and orchestration, and integration of data across systems and partners. The company reports gains in patient starts, six-month persistency, and team productivity, and delivers the product as a HIPAA-compliant, SOC 2 Type II SaaS platform. Courier Health is backed by Norwest Venture Partners. No public developer or API surface was found during enrichment; this profile captures the company identity and its published security/compliance posture.
image: https://cdn.prod.website-files.com/65e8c07a94632ffc7f93d9e0/69e55910a2b405e106f528f1_courier-health-open-graph-image-home-v2.webp
layout: provider
modified: '2026-07-18'
name: Courier Health
nav: Providers
network: true
overview: 'Courier Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Life Sciences, Biopharma, and Pharma.


  Courier Health''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/courierhealth/courierhealth-2026-07-25T210512.png
security:
- kind: domain-security
  name: Courier Health Domain Security
  slug: courierhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: courierhealth
tags:
- Company
- Healthcare
- Life Sciences
- Biopharma
- Pharma
- Patient Experience
- Patient Services
- Market Access
- Software-as-a-Service
- Artificial Intelligence
website: https://www.courierhealth.com
---
