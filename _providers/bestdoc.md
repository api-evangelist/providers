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
  url: https://www.bestdocapp.com/
- group: company
  title: ''
  type: About
  url: https://www.bestdocapp.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.bestdocapp.com/blog/
- group: build
  title: ''
  type: Integrations
  url: https://www.bestdocapp.com/integrations/
- group: operate
  title: ''
  type: Support
  url: mailto:mail@bestdocapp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bestdocapp.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bestdocapp.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.bestdocapp.com/privacy-policy/
- group: design
  href: https://artifacts.apis.io/bestdoc/conformance/bestdoc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bestdoc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bestdoc/security/bestdoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bestdoc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bestdoc/llms/bestdoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bestdoc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bestdoc/terms/bestdoc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bestdoc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bestdoc/privacy/bestdoc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bestdoc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bestdoc/compliance/bestdoc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bestdoc-compliance.yml
created: '2026-07-17'
description: BestDoc is a healthcare patient-relationship-management (PRM) company that helps hospitals improve the patient experience across inpatient and outpatient care. Its platform includes BestDoc Concierge for inpatient experience management (non-clinical requests, room food ordering, discharge management), BestDoc Practice for outpatient patient-request management, BestDoc Survey for omni-channel patient feedback, an AI Reply Assistant for automated review responses, and continued-care engagement tools. BestDoc integrates with hospital information systems (HIS), EMRs, and payment gateways. BestDoc Technology Pvt. Ltd. is an ISO 27001:2013 certified company operating from Kochi, Bangalore, and Dubai. Surfaced as a portfolio company of Accel and added to the API Evangelist network. No public developer API is currently published.
image: https://www.bestdocapp.com/wp-content/uploads/2021/11/BestDoc-Logo-2020_Horizhontal-011.png
layout: provider
modified: '2026-07-18'
name: BestDoc
nav: Providers
network: true
overview: 'BestDoc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Patient Experience, Hospitals, and Patient Relationship Management.


  BestDoc''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 12.1
      score: 14.3
      weight: 0.15
    base: 16.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 16.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bestdoc/bestdoc-2026-07-25T202757.png
security:
- kind: domain-security
  name: BestDoc Domain Security
  slug: bestdoc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bestdoc
tags:
- Company
- Healthcare
- Patient Experience
- Hospitals
- Patient Relationship Management
- Patient Feedback
- Digital Health
- India
website: https://www.bestdocapp.com/
---
