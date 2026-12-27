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
  url: https://newsela.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://newsela.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.newsela.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.newsela.com/
- group: company
  title: ''
  type: Blog
  url: https://newsela.com/blog/all
- group: start
  title: ''
  type: SignUp
  url: https://app.newsela.com/signin/
- group: start
  title: ''
  type: Login
  url: https://app.newsela.com/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solutions.newsela.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newsela.com/legal/newsela-privacy-policy
- group: agent
  href: https://artifacts.apis.io/newsela/llms/newsela-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newsela-llms.txt
- group: auth
  href: https://artifacts.apis.io/newsela/security/newsela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsela-domain-security.yml
- group: design
  href: https://artifacts.apis.io/newsela/conformance/newsela-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newsela-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://site.imsglobal.org/certifications/newsela/newsela
- group: commercial
  href: https://artifacts.apis.io/newsela/terms/newsela-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newsela-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newsela/privacy/newsela-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newsela-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newsela/compliance/newsela-compliance.yml
  title: ''
  type: Attestations
  url: compliance/newsela-compliance.yml
- group: other
  href: https://artifacts.apis.io/newsela/eligibility/newsela-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newsela-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/newsela/ai-preferences/newsela-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/newsela-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/newsela/data-license/newsela-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newsela-data-license.yml
created: '2026-07-17'
description: Newsela is a K-12 content and assessment platform that provides research-backed, engaging, differentiated reading content and AI-powered tools across ELA, social studies, STEM, and writing to support educators and drive student growth in grades 3-12. Newsela publishes no public developer API; it integrates with school systems as a certified 1EdTech (IMS Global) product supporting OneRoster 1.1 rostering, LTI v1.3 launch, and Data Privacy certification, and handles student data under FERPA, COPPA, and state student-privacy laws. Added to the API Evangelist network as a techstars portfolio company.
image: https://newsela.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Newsela
nav: Providers
network: true
overview: 'Newsela is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, K-12, and Content.


  Newsela''s developer surface includes getting-started guide, support, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 18.4
      score: 18.9
      weight: 0.15
    base: 22.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 22.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ferpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newsela/newsela-2026-08-07T185130.png
security:
- kind: domain-security
  name: Newsela Domain Security
  slug: newsela-domain-security
  summary_line: TLSv1.3 · DMARC
slug: newsela
tags:
- Company
- Education
- EdTech
- K-12
- Content
- Assessment
- Literacy
- Reading
- OneRoster
- LTI
website: https://newsela.com/
---
