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
  href: https://artifacts.apis.io/illuminate-education/security/illuminate-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/illuminate-education-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.illuminateed.com/
- group: operate
  title: FastBridge Help Center
  type: Support
  url: https://fastbridge.illuminateed.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.illuminateed.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.illuminateed.com/privacy-policy/
- group: auth
  title: Security & Privacy (FERPA / COPPA)
  type: Compliance
  url: https://www.illuminateed.com/resources/security-privacy/
- group: design
  href: https://artifacts.apis.io/illuminate-education/conformance/illuminate-education-conformance.yml
  title: Interoperability standards (LTI/OneRoster/Ed-Fi/QTI)
  type: Conformance
  url: conformance/illuminate-education-conformance.yml
- group: build
  title: Partners & Integrations
  type: Integrations
  url: https://www.illuminateed.com/partners-integrations/
- group: agent
  href: https://artifacts.apis.io/illuminate-education/llms/illuminate-education-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/illuminate-education-llms.txt
- group: other
  href: https://artifacts.apis.io/illuminate-education/privacy/illuminate-education-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/illuminate-education-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/illuminate-education/compliance/illuminate-education-compliance.yml
  title: ''
  type: Attestations
  url: compliance/illuminate-education-compliance.yml
created: '2026-07-17'
description: Illuminate Education is a K-12 education technology company providing assessment, data analytics, and Multi-Tiered System of Supports (MTSS) tools to schools and districts. Its platform serves roughly 17 million students across 5,200 schools and districts in all 50 states, taking a "whole child" approach that combines academic and social-emotional-behavioral data. Marquee products are FastBridge (universal screening and progress monitoring), DnA (standards-based assessment creation and scoring), and eduCLIMBER (MTSS collaboration and district data management). Illuminate does not publish a public developer API portal or OpenAPI; data exchange runs through education-interoperability standards (LTI 1.0/1.1 Certified, OneRoster, Ed-Fi 2.5+, QTI) and partner/SIS/LMS integrations. It is a portfolio company of Insight Partners, headquartered in Irvine, California.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/illuminate-education.png
layout: provider
modified: '2026-07-19'
name: Illuminate Education
nav: Providers
network: true
overview: 'Illuminate Education is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Assessment.


  Illuminate Education''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 18.4
      score: 22.6
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.43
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: coppa
    - jurisdiction: US
      standard: ferpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/illuminate-education/illuminate-education-2026-07-25T222110.png
security:
- kind: domain-security
  name: Illuminate Education Domain Security
  slug: illuminate-education-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: illuminate-education
tags:
- Company
- Education
- EdTech
- K-12
- Assessment
- Data Analytics
- MTSS
- Interoperability
- Student Data
website: https://www.illuminateed.com/
---
