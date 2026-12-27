---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/watsi/security/watsi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/watsi-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://watsi.org
- group: company
  title: Blog
  type: Blog
  url: https://blog.watsi.org/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/Watsi
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://watsi.org/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://watsi.org/privacy
- group: operate
  title: FAQ
  type: Support
  url: https://watsi.org/faq
- group: build
  href: https://artifacts.apis.io/watsi/packages/watsi-packages.yml
  title: Packages
  type: Packages
  url: packages/watsi-packages.yml
- group: agent
  href: https://artifacts.apis.io/watsi/llms/watsi-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/watsi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/watsi/terms/watsi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/watsi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/watsi/privacy/watsi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/watsi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/watsi/eligibility/watsi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/watsi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/watsi/ai-preferences/watsi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/watsi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/watsi/data-license/watsi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/watsi-data-license.yml
created: '2026-07-17'
description: Watsi is a San Francisco-based 501(c)(3) nonprofit crowdfunding platform that lets donors directly fund surgeries and medical care for patients in low-income countries, working through vetted medical partners across Africa, Asia, and Latin America. Founded in 2011 and the first nonprofit funded by Y Combinator, Watsi has directed more than $20 million to patient healthcare. Watsi previously published a read-only JSON API at developers.watsi.org, but that developer portal and api.watsi.org no longer resolve, so no public API surface is currently available.
image: https://avatars.githubusercontent.com/u/1034505?v=4
layout: provider
modified: '2026-07-21'
name: Watsi
nav: Providers
network: true
overview: 'Watsi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Healthcare, Crowdfunding, and Donations.


  Watsi''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.43
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/watsi/watsi-2026-09-02T170449.png
security:
- kind: domain-security
  name: Watsi Domain Security
  slug: watsi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: watsi
tags:
- Company
- Non-Profit
- Healthcare
- Crowdfunding
- Donations
- Global Health
website: https://watsi.org
---
