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
- group: auth
  href: https://artifacts.apis.io/donorperfect/well-known/donorperfect-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donorperfect-status-security.txt
- group: operate
  href: https://artifacts.apis.io/donorperfect/changelog/donorperfect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/donorperfect-changelog.yml
- group: agent
  href: https://artifacts.apis.io/donorperfect/llms/donorperfect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/donorperfect-llms.txt
- group: agent
  href: https://artifacts.apis.io/donorperfect/well-known/donorperfect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/donorperfect-well-known.yml
- group: other
  href: https://artifacts.apis.io/donorperfect/hosts/donorperfect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/donorperfect-hosts.yml
- group: other
  href: https://artifacts.apis.io/donorperfect/vendors/donorperfect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/donorperfect-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.donorperfect.com:443/company/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.donorperfect.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.donorperfect.com/integrations/volunteer-management/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.donorperfect.com:443/company/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.donorperfect.com:443/fundraising-software/pricing-guide/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.donorperfect.com:443/clients/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.donorperfect.com/blog/vote-for-the-winner-of-the-donorperfect-community-impact-award/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.donorperfect.com:443/client-services/system-implementation/
- group: auth
  href: https://artifacts.apis.io/donorperfect/security/donorperfect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donorperfect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://donorperfect.com/
- group: commercial
  href: https://artifacts.apis.io/donorperfect/terms/donorperfect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/donorperfect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/donorperfect/privacy/donorperfect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/donorperfect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/donorperfect/eligibility/donorperfect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/donorperfect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/donorperfect/ai-preferences/donorperfect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/donorperfect-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/donorperfect/data-license/donorperfect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/donorperfect-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The DonorPerfect API documentation page provides only HTML details without a machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.donorperfect.com/factsheets/api-access-feature
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: DonorPerfect provides fundraising software and a public XML API for nonprofit donor management. The platform offers tools for donation forms, event management, donor CRM, marketing, analytics, and integrations, helping organizations streamline fundraising operations and improve donor engagement.
image: https://uploads.donorperfect.com/images/new-template-home-facebook-1.png
layout: provider
modified: '2026-10-27'
name: DonorPerfect
nav: Providers
network: true
overview: 'DonorPerfect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fundraising, Non-Profit, CRM, and Software.


  DonorPerfect''s developer surface includes changelog, signup flow, pricing, engineering blog, getting-started guide, and 16 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 24.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donorperfect/donorperfect-2026-11-03T130937.png
security:
- kind: domain-security
  name: DonorPerfect Domain Security
  slug: donorperfect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: donorperfect
tags:
- Company
- Fundraising
- Non-Profit
- CRM
- Software
website: https://donorperfect.com/
---
