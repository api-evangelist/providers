---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/stackyard/plans/stackyard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackyard-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackyard/components/stackyard-components.yml
  title: ''
  type: Components
  url: components/stackyard-components.yml
- group: other
  href: https://artifacts.apis.io/stackyard/hosts/stackyard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackyard-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackyard/vendors/stackyard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackyard-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stackyard/security/stackyard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackyard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackyard.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackyard.ai/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackyard.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://stackyard.ai/vendor
- group: operate
  title: ''
  type: Support
  url: https://stackyard.ai/contact
- group: commercial
  href: https://artifacts.apis.io/stackyard/terms/stackyard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stackyard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stackyard/privacy/stackyard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stackyard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stackyard/eligibility/stackyard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stackyard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stackyard/ai-preferences/stackyard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stackyard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stackyard/data-license/stackyard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stackyard-data-license.yml
coverage:
  checked: '2026-11-19'
  detail: 'StackYard publishes no developer docs or spec: stackyard.ai/docs, /developers, /openapi.json and /llms.txt return 404, and the api.stackyard.ai backend its own front end uses answers 404 ''Not found'' at its root and at /openapi.json, /swagger.json and /graphql.'
  evidence:
  - status: 404
    url: https://stackyard.ai/docs
  - status: 404
    url: https://stackyard.ai/openapi.json
  - status: 404
    url: https://api.stackyard.ai/openapi.json
  - status: 404
    url: https://api.stackyard.ai/
  reason: no-developer-program
  state: none
created: '2026-10-19'
description: StackYard (stackyard.ai) is a directory and marketplace for AI products, operated by Arty Fishall LLC, a Delaware limited liability company. It lets buyers compare models, agents, infrastructure and developer tools, read reviews tied to verified work emails, and lets AI vendors list products free with optional labeled paid placement. No public developer API, documentation or SDK is published; the site's front end calls an undocumented JSON backend at api.stackyard.ai.
image: https://stackyard.ai/favicon.svg
layout: provider
modified: '2026-11-19'
name: StackYard
nav: Providers
network: true
overview: 'StackYard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketplace, Directory, and Reviews.


  StackYard''s developer surface includes signup flow, support, and 13 more developer resources.'
plans:
- name: StackYard Plans Pricing
  plan_count: 4
  slug: stackyard-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: StackYard Rate Limits
  slug: stackyard-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stackyard/stackyard-2026-11-03T143717.png
security:
- kind: domain-security
  name: StackYard Domain Security
  slug: stackyard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stackyard
tags:
- Company
- Artificial Intelligence
- Marketplace
- Directory
- Reviews
- AI Tools
website: https://stackyard.ai/
---
