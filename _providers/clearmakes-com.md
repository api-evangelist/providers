---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: API for ClearMakes products as documented on the ClearMakes website.
  name: ClearMakes API
  slug: clearmakes-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/clearmakes-com/plans/clearmakes-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clearmakes-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://clearmakes.com/vulnerability
- group: agent
  href: https://artifacts.apis.io/clearmakes-com/llms/clearmakes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearmakes-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/clearmakes-com/well-known/clearmakes-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearmakes-com-security.txt
- group: auth
  href: https://artifacts.apis.io/clearmakes-com/well-known/clearmakes-com-meet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clearmakes-com-meet-security.txt
- group: agent
  href: https://artifacts.apis.io/clearmakes-com/well-known/clearmakes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clearmakes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clearmakes-com/hosts/clearmakes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearmakes-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clearmakes.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clearmakes.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://clearmakes.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://clearmakes.com/press
- group: start
  title: ''
  type: Login
  url: https://clearmakes.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://clearmakes.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://clearmakes.com/guides
- group: auth
  href: https://artifacts.apis.io/clearmakes-com/security/clearmakes-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clearmakes-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clearmakes-com/security/clearmakes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearmakes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearmakes.com/
- group: commercial
  href: https://artifacts.apis.io/clearmakes-com/terms/clearmakes-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearmakes-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearmakes-com/privacy/clearmakes-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearmakes-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearmakes-com/eligibility/clearmakes-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearmakes-com-eligibility.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.clearmakes.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: 'clearmakes-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://clearmakes.com/og-clearmakes-v3.jpg
layout: provider
modified: '2026-11-03'
name: clearmakes-com
nav: Providers
network: true
overview: 'clearmakes-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Service and Remote Teams.


  clearmakes-com''s developer surface includes pricing, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: clearmakes-com Plans Pricing
  plan_count: 12
  slug: clearmakes-com-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 25.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 27.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: clearmakes-com Domain Security
  slug: clearmakes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: clearmakes-com Vulnerability Disclosure
  slug: clearmakes-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: clearmakes-com
tags:
- Customer Service
- Remote Teams
website: https://clearmakes.com/
---
