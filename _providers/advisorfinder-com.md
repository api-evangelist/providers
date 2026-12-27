---
access_model:
  confidence: medium
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/advisorfinder-com/plans/advisorfinder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advisorfinder-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/advisorfinder-com/changelog/advisorfinder-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/advisorfinder-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/advisorfinder-com/llms/advisorfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advisorfinder-com-llms.txt
- group: other
  href: https://artifacts.apis.io/advisorfinder-com/hosts/advisorfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/advisorfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/advisorfinder-com/vendors/advisorfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/advisorfinder-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://advisorfinder.com/app/signin
- group: other
  title: ''
  type: Leadership
  url: https://advisorfinder.com/team/jason-friedman
- group: operate
  title: ''
  type: ChangeLog
  url: https://advisorfinder.com/release-notes
- group: auth
  href: https://artifacts.apis.io/advisorfinder-com/security/advisorfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advisorfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advisorfinder.com/
- group: company
  title: ''
  type: Blog
  url: https://advisorfinder.com/resources-for-clients/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://advisorfinder.com/for-financial-advisors/pricing-plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://advisorfinder.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://advisorfinder.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://advisorfinder.com/help-support
- group: start
  title: ''
  type: GettingStarted
  url: https://advisorfinder.com/app/assessment
- group: commercial
  href: https://artifacts.apis.io/advisorfinder-com/terms/advisorfinder-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/advisorfinder-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/advisorfinder-com/privacy/advisorfinder-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/advisorfinder-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/advisorfinder-com/eligibility/advisorfinder-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/advisorfinder-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/advisorfinder-com/ai-preferences/advisorfinder-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/advisorfinder-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/advisorfinder-com/data-license/advisorfinder-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/advisorfinder-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found after probing standard locations on advisorfinder.com and api.advisorfinder.com.
  evidence:
  - status: 404
    url: https://advisorfinder.com/openapi.json
  - status: 404
    url: https://advisorfinder.com/openapi.yaml
  - status: 0
    url: https://api.advisorfinder.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AdvisorFinder is a free platform that helps individuals, families, and business owners find and connect with qualified financial advisors. Founded in June 2022 and publicly launched in January 2023, the service offers a marketplace and a free assessment to match users with advisors. Profiles include license and registration information from SEC and FINRA, with links to BrokerCheck and IAPD. The mission is to make financial advice accessible with no hidden fees or premium tiers.
image: https://cdn.prod.website-files.com/627ea2baa1713902cd0ee593/6517de18d6409bc054878909_og-june%202023.webp
layout: provider
modified: '2026-10-31'
name: AdvisorFinder
nav: Providers
network: true
overview: 'AdvisorFinder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Advisor, Fintech, Marketplace, and Free.


  AdvisorFinder''s developer surface includes changelog, engineering blog, pricing, support, getting-started guide, and 16 more developer resources.'
plans:
- name: AdvisorFinder Plans Pricing
  plan_count: 3
  slug: advisorfinder-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: AdvisorFinder Rate Limits
  slug: advisorfinder-com-rate-limits
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 26.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advisorfinder-com/advisorfinder-com-2026-12-08T091259.png
security:
- kind: authentication
  name: AdvisorFinder Authentication
  slug: advisorfinder-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AdvisorFinder Domain Security
  slug: advisorfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: advisorfinder-com
tags:
- Finance
- Advisor
- Fintech
- Marketplace
- Free
website: https://advisorfinder.com/
---
