---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for MultiOn platform providing AI agent tools and authentication.
  name: MultiOn API
  slug: multion-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/multion/vendors/multion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/multion-vendors.yml
- group: auth
  href: https://artifacts.apis.io/multion/authentication/multion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/multion-authentication.yml
- group: design
  href: https://artifacts.apis.io/multion/conformance/multion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/multion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/multion/llms/multion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/multion-llms.txt
- group: agent
  href: https://artifacts.apis.io/multion/well-known/multion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/multion-well-known.yml
- group: other
  href: https://artifacts.apis.io/multion/hosts/multion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/multion-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theagi.company/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theagi.company/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.theagi.company/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.multion.ai/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.multion.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.multion.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/multion/security/multion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.multion.ai
- group: commercial
  href: https://artifacts.apis.io/multion/terms/multion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/multion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/multion/eligibility/multion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/multion-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/multion/data-license/multion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/multion-data-license.yml
created: '2026-10-13'
description: MultiOn is a technology company focused on providing advanced AI-driven automation solutions for enterprise workflows. It offers a platform that integrates private action AI agents into phone and device interfaces, enabling hands-free task execution, intelligent assistance, and customizable automation. The company emphasizes privacy, security, and high task success rates, targeting businesses seeking to streamline operations through AI-powered agents.
image: https://framerusercontent.com/images/lp8JHZU8ZNH9UTmwKrJIGDIBQQ.png
layout: provider
modified: '2026-10-13'
name: MultiOn
nav: Providers
network: true
overview: 'MultiOn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Enterprise, and Platform.


  MultiOn''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 22.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.76
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 22.8
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/multion/multion-2026-11-03T135917.png
security:
- kind: authentication
  name: MultiOn Authentication
  slug: multion-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MultiOn Domain Security
  slug: multion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: multion
tags:
- Company
- Artificial Intelligence
- Automation
- Enterprise
- Platform
website: https://www.multion.ai
---
