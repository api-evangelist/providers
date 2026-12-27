---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://aoneschools.com'', ''status'': 301, ''note'': ''declared website redirects to https://aone.com.my/ — a different registrable domain (aoneschools.com -> aone.com.my), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://aoneschools.com
- group: company
  title: ''
  type: Blog
  url: https://aone.com.my/blog/
- group: operate
  title: ''
  type: Support
  url: https://aone.com.my/contact/
- group: start
  title: ''
  type: Login
  url: https://app.aoneschools.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aone.com.my/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aone.com.my/privacy_policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/my-aone-learning
- group: agent
  href: https://artifacts.apis.io/aone/llms/aone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aone-llms.txt
- group: auth
  href: https://artifacts.apis.io/aone/security/aone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aone-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aone/terms/aone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aone-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aone/privacy/aone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aone/eligibility/aone-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aone-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aone/ai-preferences/aone-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aone-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aone/data-license/aone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aone-data-license.yml
created: '2026-07-17'
description: AOne is a Malaysia-based learning-centre management software company (operating publicly as AOneSchools) whose all-in-one platform is used by 4,000+ tuition centres, preschools, enrichment centres, sports academies, and language centres to automate billing, LHDN e-invoicing, attendance tracking, student and class management, and parent communication across connected web and mobile apps. It was added to the API Evangelist network as a 500 Global portfolio company. The company's public surface today is a marketing website (aone.com.my) and a customer login/app at app.aoneschools.com; no public developer API, OpenAPI specification, or /.well-known discovery surface is currently published.
image: https://aone.com.my/wp-content/uploads/2025/12/Aone_WEB_LOGO31.png
layout: provider
modified: '2026-07-17'
name: AOne
nav: Providers
network: true
overview: 'AOne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, LMS, and School Management.


  AOne''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.4
      score: 7.4
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aone/aone-2026-07-25T200550.png
security:
- kind: domain-security
  name: AOne Domain Security
  slug: aone-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aone
tags:
- Company
- Education
- EdTech
- LMS
- School Management
- Tuition Centre
- Software-as-a-Service
- Malaysia
website: https://aoneschools.com
---
