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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/medhok-hearst-communications/security/medhok-hearst-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medhok-hearst-communications-domain-security.yml
- group: design
  href: https://artifacts.apis.io/medhok-hearst-communications/conformance/medhok-hearst-communications-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medhok-hearst-communications-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://mhk.com/
- group: agent
  href: https://artifacts.apis.io/medhok-hearst-communications/llms/medhok-hearst-communications-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medhok-hearst-communications-llms.txt
- group: company
  title: ''
  type: Website
  url: https://mhk.com/
- group: company
  title: ''
  type: Blog
  url: https://mhk.com/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://mhk.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://mhk.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mhk.com/privacy-notice/
- group: company
  title: ''
  type: Partners
  url: https://mhk.com/about-us/partners/
- group: other
  href: https://artifacts.apis.io/medhok-hearst-communications/privacy/medhok-hearst-communications-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medhok-hearst-communications-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medhok-hearst-communications/compliance/medhok-hearst-communications-compliance.yml
  title: ''
  type: Attestations
  url: compliance/medhok-hearst-communications-compliance.yml
created: '2026-07-17'
description: MHK (formerly MedHOK), part of Hearst Health, is a healthcare technology company providing a unified SaaS platform for health plans and payers. Its CareProminence suite spans utilization management, care management, complaints/appeals and grievances, pharmacy management, population health and quality management, and interoperability (the MHK Interop Suite), while its MarketProminence suite covers enrollment and member maintenance, premium billing, financial reconciliation, and member web portals. MHK helps Medicare, Medicaid, and commercial health plans streamline operations, ensure regulatory compliance, and improve the member experience. The MHK Interop Suite supports FHIR, SMART on FHIR, Da Vinci, and CMS-0057 interoperability requirements. MHK publishes HITRUST and ISO 27001 certification and NCQA prevalidation. The company operates a public marketing and resource site but does not publish a public developer portal or API program.
image: https://mhk.com/wp-content/uploads/elementor/thumbs/MHK-4438_WebsiteHomePage_Icons__DataConsolidation-rcvhp6cqxua6rxais8hgwdo3rftrfo8dv8tczelxfu.png
layout: provider
modified: '2026-07-20'
name: MedHOK (Hearst Communications)
nav: Providers
network: true
overview: 'MedHOK (Hearst Communications) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Plans, Payers, and Care Management.


  MedHOK (Hearst Communications)''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 12.1
      score: 19.1
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medhok-hearst-communications/medhok-hearst-communications-2026-08-07T172323.png
security:
- kind: domain-security
  name: MedHOK (Hearst Communications) Domain Security
  slug: medhok-hearst-communications-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medhok-hearst-communications
tags:
- Company
- Healthcare
- Health Plans
- Payers
- Care Management
- Utilization Management
- Interoperability
- FHIR
- Compliance
website: https://mhk.com/
---
