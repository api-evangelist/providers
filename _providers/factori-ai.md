---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Factori Agentic Access
  operation_count: 6
  slug: factori-ai-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.factori.ai
  baseurl_source: declared
  description: The People API from Factori — 2 operation(s) for people.
  name: Factori People API
  slug: factori-ai-people-api
- baseURL: https://api.factori.ai
  baseurl_source: declared
  description: The Poi API from Factori — 4 operation(s) for poi.
  name: Factori Poi API
  slug: factori-ai-poi-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/factori-ai/capabilities/factori-ai-capability-edges.yml
  title: Factori Business Capability Map
  type: CapabilityMap
  url: capabilities/factori-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/factori-ai/agentic-access/factori-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/factori-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/factori-ai/rate-limits/factori-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/factori-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/factori-ai/rules/factori-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/factori-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/factori-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/factori-ai/authentication/factori-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/factori-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/factori-ai/errors/factori-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/factori-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/factori-ai/conformance/factori-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/factori-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/factori-ai/llms/factori-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/factori-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/factori-ai/well-known/factori-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/factori-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/factori-ai/hosts/factori-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factori-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/factori-ai/vendors/factori-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/factori-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/factori-ai/packages/factori-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/factori-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/factori-ai/packages/factori-ai-packages.yml
  title: ''
  type: Packages
  url: packages/factori-ai-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://factori.ai/trust-center/
- group: auth
  href: https://artifacts.apis.io/factori-ai/security/factori-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factori-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factori.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.factori.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.factori.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.factori.ai/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.factori.ai/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://factori.ai/talk-to-an-expert/
- group: company
  title: ''
  type: Blog
  url: https://factori.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://factori.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://factori.ai/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://docs.factori.ai/docs/create-your-api-keys
- group: commercial
  href: https://artifacts.apis.io/factori-ai/terms/factori-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/factori-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/factori-ai/privacy/factori-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/factori-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/factori-ai/eligibility/factori-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/factori-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/factori-ai/ai-preferences/factori-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/factori-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/factori-ai/data-license/factori-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/factori-ai-data-license.yml
created: '2026-11-07'
description: Factori.ai is the Real-World Forecasting Layer for enterprises, converting external signals such as events, places, mobility, weather, traffic, economics, property, points of interest, people, and real-world graph data into model-ready features, enriched datasets, audience intelligence, and explainable forecasts for retail site selection, demand forecasting, marketing planning, adtech, and martech use cases.
image: https://factori.ai/wp-content/uploads/2026/01/factori-1.png
layout: provider
modified: '2026-11-07'
name: Factori
nav: Providers
network: true
overview: 'Factori publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: People API and Poi API. Tagged areas include Artificial Intelligence, Real-World Data, Forecasting, Enterprise, and Analytics.


  The Factori catalog on APIs.io includes 1 Spectral governance ruleset.


  Factori''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 24 more developer resources.'
plans:
- name: Factori Plans Pricing
  plan_count: 0
  slug: factori-ai-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Factori Rate Limits
  slug: factori-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Factori API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: factori-ai-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.75
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 57.8
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Factori Authentication
  slug: factori-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Factori Domain Security
  slug: factori-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: by-address
  slug: factori-ai-by-address
  url: https://artifacts.apis.io/factori-ai/skills/factori-ai-by-address.md
- name: by-attributes
  slug: factori-ai-by-attributes
  url: https://artifacts.apis.io/factori-ai/skills/factori-ai-by-attributes.md
- name: by-location
  slug: factori-ai-by-location
  url: https://artifacts.apis.io/factori-ai/skills/factori-ai-by-location.md
- name: get-new-endpoint
  slug: factori-ai-get_new-endpoint
  url: https://artifacts.apis.io/factori-ai/skills/factori-ai-get_new-endpoint.md
- name: poi-id
  slug: factori-ai-poi-id
  url: https://artifacts.apis.io/factori-ai/skills/factori-ai-poi-id.md
- name: post-peoplev3search-1
  slug: factori-ai-post_peoplev3search-1
  url: https://artifacts.apis.io/factori-ai/skills/factori-ai-post_peoplev3search-1.md
slug: factori-ai
tags:
- Artificial Intelligence
- Real-World Data
- Forecasting
- Enterprise
- Analytics
website: https://factori.ai/
---
