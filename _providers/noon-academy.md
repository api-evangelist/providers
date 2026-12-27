---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://learnatnoon.com'', ''status'': 302, ''note'': ''declared website redirects to https://www.noonacademy.com/ — a different registrable domain (learnatnoon.com -> noonacademy.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://learnatnoon.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noonacademy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noonacademy.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/noonAcademy
- group: auth
  href: https://artifacts.apis.io/noon-academy/security/noon-academy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noon-academy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/noon-academy/terms/noon-academy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noon-academy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noon-academy/privacy/noon-academy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noon-academy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noon-academy/eligibility/noon-academy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noon-academy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/noon-academy/data-license/noon-academy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noon-academy-data-license.yml
created: '2026-07-17'
description: Noon Academy (Noon) is a social learning platform where students study alongside their friends in live, teacher-led group classes. Operated by Noon Tech Limited and headquartered in Riyadh, Saudi Arabia, the company serves more than 12 million students and over 100,000 teachers across five countries, primarily in the Middle East and South Asia. Noon is a consumer education product delivered through student and teacher apps and a web experience; it does not currently publish a public developer API, SDKs, or a developer portal. This API Evangelist profile was created from a 500 Global portfolio lead and enriched with the company's public identity and domain-security posture.
image: https://avatars.githubusercontent.com/u/37176197?v=4
layout: provider
modified: '2026-07-20'
name: Noon Academy
nav: Providers
network: true
overview: Noon Academy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Social Learning, and E-Learning.
random_paper: 11
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.1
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
screenshot: https://apis.io/screenshots/noon-academy/noon-academy-2026-08-07T185501.png
security:
- kind: domain-security
  name: Noon Academy Domain Security
  slug: noon-academy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: noon-academy
tags:
- Company
- Education
- EdTech
- Social Learning
- E-Learning
- Tutoring
website: https://learnatnoon.com
---
