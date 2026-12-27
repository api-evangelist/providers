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
- group: design
  href: https://artifacts.apis.io/donorsearch/conformance/donorsearch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/donorsearch-conformance.yml
- group: other
  href: https://artifacts.apis.io/donorsearch/hosts/donorsearch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/donorsearch-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.donorsearch.net/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.donorsearch.net/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://www.donorsearch.net/team/jay-frost/
- group: auth
  href: https://artifacts.apis.io/donorsearch/security/donorsearch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donorsearch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://donorsearch.net/
- group: docs
  title: ''
  type: APIReference
  url: https://www.donorsearch.net/api-integrations/
- group: docs
  title: ''
  type: Documentation
  url: https://www.donorsearch.net/api-integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.donorsearch.net/type/blog/
- group: commercial
  href: https://artifacts.apis.io/donorsearch/terms/donorsearch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/donorsearch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/donorsearch/privacy/donorsearch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donorsearch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/donorsearch/eligibility/donorsearch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/donorsearch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/donorsearch/ai-preferences/donorsearch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/donorsearch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/donorsearch/data-license/donorsearch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/donorsearch-data-license.yml
created: '2026-10-27'
description: DonorSearch provides a cloud‑based platform for donor prospect research, wealth screening, and fundraising intelligence. Leveraging AI and extensive donor data, it helps nonprofit organizations identify high‑value prospects, personalize outreach, and optimize campaign performance. The service includes API access for programmatic integration, enabling partners to embed donor insights directly into their applications and workflows.
image: https://www.donorsearch.net/wp-content/uploads/2021/06/cropped-DonorSearch-D-01-01-e1622565752180.png
layout: provider
modified: '2026-10-27'
name: DonorSearch
nav: Providers
network: true
overview: 'DonorSearch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Fundraising, and Donor Research.


  DonorSearch''s developer surface includes API reference, documentation, engineering blog, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 41.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donorsearch/donorsearch-2026-11-03T130938.png
security:
- kind: domain-security
  name: DonorSearch Domain Security
  slug: donorsearch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: donorsearch
tags:
- Company
- Non-Profit
- Fundraising
- Donor Research
website: https://donorsearch.net/
---
