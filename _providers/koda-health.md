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
    mcp_server: platform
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.kodahealthcare.com/
- group: company
  title: ''
  type: About
  url: https://www.kodahealthcare.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.kodahealthcare.com/latest-news-insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kodahealthcare.com/feed/
- group: start
  title: ''
  type: Login
  url: https://app.kodahealthcare.com/
- group: operate
  title: ''
  type: Support
  url: https://koda.health/faq-help/
- group: operate
  title: ''
  type: FAQ
  url: https://www.kodahealthcare.com/faqs/
- group: operate
  title: ''
  type: Contact
  url: https://www.kodahealthcare.com/book-a-demo/
- group: start
  title: ''
  type: Demo
  url: https://www.kodahealthcare.com/book-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kodahealthcare.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kodahealthcare.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Koda-Health
- group: company
  title: ''
  type: PressKit
  url: https://www.kodahealthcare.com/press-kit/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.kodahealthcare.com/case-studies/
- group: company
  title: ''
  type: Careers
  url: https://www.kodahealthcare.com/careers/
- group: auth
  href: https://artifacts.apis.io/koda-health/conformance/koda-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/koda-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/koda-health/conformance/koda-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koda-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/koda-health/security/koda-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koda-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/koda-health/llms/koda-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koda-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/koda-health/terms/koda-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/koda-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/koda-health/privacy/koda-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/koda-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/koda-health/eligibility/koda-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/koda-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/koda-health/ai-preferences/koda-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/koda-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/koda-health/data-license/koda-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/koda-health-data-license.yml
created: '2026-07-17'
description: Koda Health is a Houston-based digital health company whose AI-enhanced patient decision support platform digitizes serious illness planning for health systems, health plans, and value-based care organizations. Its two solutions — Advance Care Planning (ACP) and Kidney Action Planning (KAP) for chronic kidney disease — walk patients through video-guided, interactive goals-of-care conversations and produce legally compliant advance directives, medical power of attorney, and POLST/DNR documents with digital signing and notarization across all 50 states. Completed plans are pushed into the provider's EMR through an integration Koda states meets HL7 FHIR standards, and can be shared with care teams, payors, and family. KodaCares adds human Patient Advocates for complex cases. Koda publishes no public developer portal, API documentation, or SDKs; its API host (api.kodahealthcare.com) is a closed backend serving the app, and EMR interoperability is delivered through partner and health-system
  integrations rather than a self-serve public API.
image: https://www.kodahealthcare.com/wp-content/uploads/2024/10/KodaHealth-ShareImage.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.kodahealthcare.com over HTTP.
  name: Koda Health MCP Server
  slug: koda-health
modified: '2026-07-19'
name: Koda Health
nav: Providers
network: true
overview: 'Koda Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Advance Care Planning, and Serious Illness Care.


  Koda Health''s developer surface includes engineering blog, support, FAQ, and 21 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 12.1
      score: 17.0
      weight: 0.15
    base: 19.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.55
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.6
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitech
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koda-health/koda-health-2026-07-25T224040.png
security:
- kind: domain-security
  name: Koda Health Domain Security
  slug: koda-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: koda-health
tags:
- Company
- Healthcare
- Digital Health
- Advance Care Planning
- Serious Illness Care
- Chronic Kidney Disease
- Patient Engagement
- Clinical Decision Support
- EMR Integration
- FHIR
- Interoperability
- HIPAA
- Value-Based Care
website: https://www.kodahealthcare.com/
---
