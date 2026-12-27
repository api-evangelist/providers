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
  type: BlogRSS
  url: https://blog.virtualinternships.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/virtual-internship-partners/security/virtual-internship-partners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtual-internship-partners-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://virtualinternships.com
- group: agent
  href: https://artifacts.apis.io/virtual-internship-partners/llms/virtual-internship-partners-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virtual-internship-partners-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.virtualinternships.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.virtualinternships.com/policies/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.virtualinternships.com/policies/privacy
- group: commercial
  href: https://artifacts.apis.io/virtual-internship-partners/terms/virtual-internship-partners-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virtual-internship-partners-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virtual-internship-partners/privacy/virtual-internship-partners-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virtual-internship-partners-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/virtual-internship-partners/eligibility/virtual-internship-partners-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/virtual-internship-partners-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/virtual-internship-partners/ai-preferences/virtual-internship-partners-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/virtual-internship-partners-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/virtual-internship-partners/data-license/virtual-internship-partners-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/virtual-internship-partners-data-license.yml
created: '2026-07-17'
description: Virtual Internships (Virtual Internship Partners) is a global EdTech platform that connects learners, universities, and host companies to deliver guaranteed remote internships across career fields including finance, legal, healthcare, media and communications, supply chain, hospitality, real estate, HR, and sustainability. Backed by 500 Global, it pairs students and graduates with mentored, project-based work experience at companies worldwide. Added to the API Evangelist network from a VC portfolio and enriched by the pipeline; the company publishes a marketing website and a Rank Math llms.txt but exposes no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/virtual-internship-partners.png
layout: provider
modified: '2026-10-06'
name: Virtual Internship Partners
nav: Providers
network: true
overview: 'Virtual Internship Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Internships, and Careers.


  Virtual Internship Partners'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virtual-internship-partners/virtual-internship-partners-2026-09-02T170017.png
security:
- kind: domain-security
  name: Virtual Internship Partners Domain Security
  slug: virtual-internship-partners-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: virtual-internship-partners
tags:
- Company
- Education
- EdTech
- Internships
- Careers
- Workforce
- Remote Work
website: https://virtualinternships.com
---
