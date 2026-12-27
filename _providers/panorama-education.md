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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.panoramaed.com
- group: build
  title: ''
  type: Integrations
  url: https://www.panoramaed.com/products/student-success/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.panoramaed.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.panoramaed.com/about/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.panoramaed.com/about/privacy/website-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.panoramaed.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.panoramaed.com/demo
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.panoramaed.com/about/privacy/safety-trust
- group: auth
  title: ''
  type: Compliance
  url: https://www.panoramaed.com/about/privacy/safety-trust
- group: design
  href: https://artifacts.apis.io/panorama-education/conformance/panorama-education-conformance.yml
  title: ''
  type: Conformance
  url: conformance/panorama-education-conformance.yml
- group: auth
  href: https://artifacts.apis.io/panorama-education/security/panorama-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panorama-education-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/panorama-education/well-known/panorama-education-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/panorama-education-well-known.yml
- group: agent
  href: https://artifacts.apis.io/panorama-education/llms/panorama-education-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/panorama-education-llms.txt
- group: other
  href: https://artifacts.apis.io/panorama-education/compliance/panorama-education-compliance.yml
  title: ''
  type: Attestations
  url: compliance/panorama-education-compliance.yml
created: '2026-07-17'
description: Panorama Education is a K-12 education technology company whose student success platform is used by thousands of school districts to turn student data into action across academics and behavior (MTSS/RTI), universal screening, social- emotional learning (SEL) and survey instruments, attendance, graduation planning, and family and staff engagement. The platform ingests data nightly from 24+ student information systems, learning management systems, and 100+ benchmark and state assessments using the OneRoster standard and secure file transfer. Panorama does not publish a public self-service developer API; integrations are delivered as managed B2B data synchronization. The company is SOC 2 Type 2 attested, 1EdTech Data Privacy certified, ESSA Level II/IV rated, and a Student Privacy Pledge signatory (FERPA/COPPA/PPRA/CCPA aligned).
image: https://www.panoramaed.com/hubfs/panorama-education-district-view.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.panoramaed.com over HTTP.
  name: Panorama Education MCP Server
  slug: panorama-education
modified: '2026-07-20'
name: Panorama Education
nav: Providers
network: true
overview: 'Panorama Education is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Student Success.


  Panorama Education''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 18.4
      score: 27.4
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: coppa
    - jurisdiction: US
      standard: ferpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/panorama-education/panorama-education-2026-08-07T191335.png
security:
- kind: domain-security
  name: Panorama Education Domain Security
  slug: panorama-education-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Panorama Education Trust Center
  slug: panorama-education-trust-center
  summary_line: SOC 2 Type 2, 1EdTech Data Privacy Certification, ESSA Level II, ESSA Level IV, Student Privacy Pledge, Common Sense Privacy, TrustEd Apps Data Privacy Certified
slug: panorama-education
tags:
- Company
- Education
- EdTech
- K-12
- Student Success
- Social Emotional Learning
- Analytics
- Surveys
website: https://www.panoramaed.com
---
