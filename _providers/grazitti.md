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
- group: agent
  href: https://artifacts.apis.io/grazitti/llms/grazitti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grazitti-llms.txt
- group: other
  href: https://artifacts.apis.io/grazitti/hosts/grazitti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grazitti-hosts.yml
- group: other
  href: https://artifacts.apis.io/grazitti/vendors/grazitti-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grazitti-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grazitti.com/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.grazitti.com/solutions/by-business-function/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grazitti.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.grazitti.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.grazitti.com/blog/
- group: auth
  href: https://artifacts.apis.io/grazitti/security/grazitti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grazitti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grazitti.com/
- group: commercial
  href: https://artifacts.apis.io/grazitti/terms/grazitti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grazitti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grazitti/privacy/grazitti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grazitti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grazitti/eligibility/grazitti-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grazitti-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grazitti/ai-preferences/grazitti-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grazitti-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grazitti/data-license/grazitti-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grazitti-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://grazitti.com/
  reason: no-developer-program
  state: none
created: '2026-10-20'
description: Grazitti Interactive is a Marketing Technology Company specializing in Marketo and Salesforce consulting, community building, data science, demand generation, and web development services. Founded in 2008, they provide expertise in marketing automation, CRM integration, and digital transformation for enterprises.
image: https://www.grazitti.com/wp-content/uploads/2020/05/og-grazitti.png
layout: provider
modified: '2026-10-20'
name: Grazitti Interactive
nav: Providers
network: true
overview: 'Grazitti Interactive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Technology, Marketo, Salesforce, and Data Science.


  Grazitti Interactive''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.77
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 5.8
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grazitti/grazitti-2026-11-03T133028.png
security:
- kind: domain-security
  name: Grazitti Interactive Domain Security
  slug: grazitti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grazitti
tags:
- Company
- Marketing Technology
- Marketo
- Salesforce
- Data Science
website: https://grazitti.com/
---
