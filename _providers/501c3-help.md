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
api_count: 1
apis:
- description: Provides services to help nonprofit organizations establish and run a 501(c)(3) status, as described on the homepage.
  name: 501c3.help API
  slug: 501c3-help-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/501c3-help/llms/501c3-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/501c3-help-llms.txt
- group: other
  href: https://artifacts.apis.io/501c3-help/hosts/501c3-help-hosts.yml
  title: ''
  type: Hosts
  url: hosts/501c3-help-hosts.yml
- group: other
  href: https://artifacts.apis.io/501c3-help/vendors/501c3-help-vendors.yml
  title: ''
  type: Vendors
  url: vendors/501c3-help-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://501c3.help/tos/
- group: start
  title: ''
  type: SignUp
  url: https://501c3.help/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://501c3.help/privacy_policy/
- group: auth
  href: https://artifacts.apis.io/501c3-help/security/501c3-help-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/501c3-help-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://501c3.help/
- group: docs
  title: ''
  type: Documentation
  url: https://501c3.help/mcp/
- group: commercial
  href: https://artifacts.apis.io/501c3-help/terms/501c3-help-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/501c3-help-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/501c3-help/privacy/501c3-help-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/501c3-help-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/501c3-help/eligibility/501c3-help-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/501c3-help-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/501c3-help/ai-preferences/501c3-help-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/501c3-help-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/501c3-help/data-license/501c3-help-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/501c3-help-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No public API documentation or machine‑readable contract was found on the provider's site.
  evidence:
  - status: 0
    url: https://api.501c3.help/openapi.json
  - status: 0
    url: https://api.501c3.help/openapi.yaml
  reason: no-developer-program
  state: none
created: '2026-10-31'
description: 501c3.HELP provides comprehensive services to help nonprofit organizations establish and run a 501(c)(3) status in the United States. It offers legal guidance, operational tools, funding resources, and ongoing support across all 50 states, empowering founders to unlock grants, tax benefits, and cloud credits while ensuring compliance and sustainable growth.
image: https://501c3.help/images/og-image-v2.jpg
layout: provider
modified: '2026-10-31'
name: 501c3.HELP
nav: Providers
network: true
overview: '501c3.HELP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Legal, Funding, and Education.


  501c3.HELP''s developer surface includes signup flow, documentation, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/501c3-help/501c3-help-2026-12-08T090652.png
security:
- kind: domain-security
  name: 501c3.HELP Domain Security
  slug: 501c3-help-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 501c3-help
tags:
- Non-Profit
- Legal
- Funding
- Education
website: https://501c3.help/
---
