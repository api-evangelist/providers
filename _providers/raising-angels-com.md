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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Raising Angels Agentic Access
  operation_count: 5
  slug: raising-angels-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.raising-angels.com/v1
  baseurl_source: declared
  description: The Daily API from Raising Angels — 1 operation(s) for daily.
  name: Raising Angels Daily API
  slug: raising-angels-com-daily-api
- baseURL: https://api.raising-angels.com/v1
  baseurl_source: declared
  description: The Interpret API from Raising Angels — 1 operation(s) for interpret.
  name: Raising Angels Interpret API
  slug: raising-angels-com-interpret-api
- baseURL: https://api.raising-angels.com/v1
  baseurl_source: declared
  description: The Numbers API from Raising Angels — 3 operation(s) for numbers.
  name: Raising Angels Numbers API
  slug: raising-angels-com-numbers-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/raising-angels-com/agentic-access/raising-angels-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/raising-angels-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/raising-angels-com/rules/raising-angels-com-rules.yml
  title: ''
  type: Spectral
  url: rules/raising-angels-com-rules.yml
- group: design
  href: https://artifacts.apis.io/raising-angels-com/errors/raising-angels-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/raising-angels-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/raising-angels-com/conformance/raising-angels-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/raising-angels-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/raising-angels-com/llms/raising-angels-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raising-angels-com-llms.txt
- group: other
  href: https://artifacts.apis.io/raising-angels-com/hosts/raising-angels-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raising-angels-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/raising-angels-com/vendors/raising-angels-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raising-angels-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raising-angels.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://raising-angels.com/blog/
- group: auth
  href: https://artifacts.apis.io/raising-angels-com/security/raising-angels-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raising-angels-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raising-angels.com/
created: '2026-11-22'
description: Raising Angels provides spiritual guidance through angel numbers and numerology. Their website offers free tools, calculators, and extensive articles to help users interpret number sightings, explore life path numbers, personal year forecasts, and more, fostering personal reflection and insight.
image: https://www.raising-angels.com/_assets/raising-angels-og-homepage.png
layout: provider
modified: '2026-11-22'
name: Raising Angels
nav: Providers
network: true
overview: 'Raising Angels publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Daily API, Interpret API, and Numbers API. Tagged areas include Spirituality, Numerology, Angel Numbers, and Guidance.


  The Raising Angels catalog on APIs.io includes 1 Spectral governance ruleset.


  Raising Angels'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Raising Angels API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: raising-angels-com-rules
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.81
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 46.4
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Raising Angels Domain Security
  slug: raising-angels-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: raising-angels-com
tags:
- Spirituality
- Numerology
- Angel Numbers
- Guidance
website: https://raising-angels.com/
---
