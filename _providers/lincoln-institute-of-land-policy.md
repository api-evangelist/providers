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
- group: other
  href: https://artifacts.apis.io/lincoln-institute-of-land-policy/hosts/lincoln-institute-of-land-policy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lincoln-institute-of-land-policy-hosts.yml
- group: other
  href: https://artifacts.apis.io/lincoln-institute-of-land-policy/vendors/lincoln-institute-of-land-policy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lincoln-institute-of-land-policy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lincolninst.edu/terms-service/
- group: start
  title: ''
  type: SignUp
  url: https://go.lincolninst.edu/sign-up-for-land-lines
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lincolninst.edu/privacy/
- group: auth
  href: https://artifacts.apis.io/lincoln-institute-of-land-policy/security/lincoln-institute-of-land-policy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lincoln-institute-of-land-policy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lincolninst.edu
- group: commercial
  href: https://artifacts.apis.io/lincoln-institute-of-land-policy/terms/lincoln-institute-of-land-policy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lincoln-institute-of-land-policy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lincoln-institute-of-land-policy/privacy/lincoln-institute-of-land-policy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lincoln-institute-of-land-policy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lincoln-institute-of-land-policy/eligibility/lincoln-institute-of-land-policy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lincoln-institute-of-land-policy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lincoln-institute-of-land-policy/ai-preferences/lincoln-institute-of-land-policy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lincoln-institute-of-land-policy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lincoln-institute-of-land-policy/data-license/lincoln-institute-of-land-policy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lincoln-institute-of-land-policy-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: The Lincoln Institute of Land Policy website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.lincolninst.edu
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: The Lincoln Institute of Land Policy is a nonprofit research organization dedicated to improving the use, taxation, and stewardship of land. It conducts interdisciplinary research, provides policy analysis, and offers educational resources on land economics, land use, and fiscal systems. The institute engages scholars, policymakers, and practitioners worldwide to develop data-driven solutions for sustainable land management and equitable land taxation.
layout: provider
modified: '2026-10-26'
name: Lincoln Institute of Land Policy
nav: Providers
network: true
overview: 'Lincoln Institute of Land Policy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Land Policy, Non-Profit, and Education.


  Lincoln Institute of Land Policy''s developer surface includes signup flow and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lincoln-institute-of-land-policy/lincoln-institute-of-land-policy-2026-11-03T134905.png
security:
- kind: domain-security
  name: Lincoln Institute of Land Policy Domain Security
  slug: lincoln-institute-of-land-policy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lincoln-institute-of-land-policy
tags:
- Company
- Research
- Land Policy
- Non-Profit
- Education
website: https://www.lincolninst.edu
---
