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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Domain intelligence and persistent draft hosting API.
  name: Scopeweb API
  slug: scopeweb-api
- baseURL: https://api.scopeweb.io
  baseurl_source: declared
  description: 'Domain intelligence and persistent draft hosting. Read /llms.txt first: the epistemic guarantees (unknown is never available; three-state resolves; versioned identifiers) determine how results must be'
  name: Scopeweb Api API
  slug: scopeweb-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/scopeweb-io/rules/scopeweb-io-rules.yml
  title: ''
  type: Spectral
  url: rules/scopeweb-io-rules.yml
- group: design
  href: https://artifacts.apis.io/scopeweb-io/conformance/scopeweb-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scopeweb-io-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/scopeweb-io/plans/scopeweb-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scopeweb-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/scopeweb-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scopeweb-io/errors/scopeweb-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scopeweb-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/scopeweb-io/llms/scopeweb-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scopeweb-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/scopeweb-io/well-known/scopeweb-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scopeweb-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/scopeweb-io/hosts/scopeweb-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scopeweb-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/scopeweb-io/vendors/scopeweb-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scopeweb-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scopeweb.io/terms
- group: operate
  title: ''
  type: Support
  url: https://scopeweb.io/tld/help
- group: auth
  title: ''
  type: Security
  url: https://scopeweb.io/tld/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scopeweb.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scopeweb.io/pricing-page
- group: company
  title: ''
  type: Newsroom
  url: https://scopeweb.io/tld/news
- group: other
  title: ''
  type: Leadership
  url: https://scopeweb.io/tld/team
- group: company
  title: ''
  type: Blog
  url: https://scopeweb.io/tld/blog
- group: auth
  href: https://artifacts.apis.io/scopeweb-io/security/scopeweb-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scopeweb-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scopeweb.io/
created: '2026-11-23'
description: 'scopeweb-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://scopeweb.io/card/scopeweb.io.png
layout: provider
modified: '2026-11-23'
name: scopeweb-io
nav: Providers
network: true
overview: 'scopeweb-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Scopeweb Api API, and 1 more. Tagged areas include Reseller, Tucows, OpenSRS, and ICANN.


  The scopeweb-io catalog on APIs.io includes 1 Spectral governance ruleset.


  scopeweb-io''s developer surface includes support, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: scopeweb-io Plans Pricing
  plan_count: 1
  slug: scopeweb-io-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: scopeweb-io API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: scopeweb-io-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 8.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 13.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: scopeweb-io Domain Security
  slug: scopeweb-io-domain-security
  summary_line: TLSv1.3
slug: scopeweb-io
tags:
- Reseller
- Tucows
- OpenSRS
- ICANN
website: https://scopeweb.io/
---
