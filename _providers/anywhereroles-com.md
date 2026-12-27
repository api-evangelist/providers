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
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 5.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server providing remote job listings and tool list.
  name: AnywhereRoles MCP
  slug: anywhereroles-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/anywhereroles-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/anywhereroles-com/llms/anywhereroles-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anywhereroles-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/anywhereroles-com/mcp/anywhereroles-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anywhereroles-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anywhereroles-com/well-known/anywhereroles-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anywhereroles-com-security.txt
- group: agent
  href: https://artifacts.apis.io/anywhereroles-com/well-known/anywhereroles-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anywhereroles-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/anywhereroles-com/hosts/anywhereroles-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anywhereroles-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/anywhereroles-com/vendors/anywhereroles-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anywhereroles-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://anywhereroles.com/jobs/tag/registered-nurse
- group: auth
  title: ''
  type: Security
  url: https://anywhereroles.com/jobs/tag/security
- group: other
  title: ''
  type: Leadership
  url: https://anywhereroles.com/jobs/tag/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://anywhereroles.com/jobs/tag/documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anywhereroles.com/developers
- group: auth
  href: https://artifacts.apis.io/anywhereroles-com/security/anywhereroles-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anywhereroles-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anywhereroles-com/security/anywhereroles-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anywhereroles-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anywhereroles.com/
- group: company
  title: ''
  type: Blog
  url: https://anywhereroles.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://anywhereroles.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anywhereroles.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anywhereroles.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://anywhereroles.com/support
- group: commercial
  href: https://artifacts.apis.io/anywhereroles-com/terms/anywhereroles-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anywhereroles-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anywhereroles-com/privacy/anywhereroles-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anywhereroles-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anywhereroles-com/eligibility/anywhereroles-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anywhereroles-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anywhereroles-com/ai-preferences/anywhereroles-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anywhereroles-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anywhereroles-com/data-license/anywhereroles-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anywhereroles-com-data-license.yml
created: '2026-11-01'
description: AnywhereRoles aggregates remote job listings from multiple sources, providing a searchable platform where users can compare salaries, filter by category, and apply directly. The service offers both a web interface and native mobile apps for iOS and Android, enabling users to save roles, track applications, and receive weekly curated newsletters. Built by an independent developer, the platform remains free to use, supported by voluntary tips, and emphasizes privacy with minimal data collection.
image: https://anywhereroles.com/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at anywhereroles.com.
  name: AnywhereRoles MCP Server
  slug: anywhereroles-com-mcp-yml
modified: '2026-11-01'
name: AnywhereRoles
nav: Providers
network: true
overview: 'AnywhereRoles is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Jobs, Job Search, Aggregator, Software-as-a-Service, and Productivity.


  AnywhereRoles'' developer surface includes signup flow, documentation, engineering blog, pricing, support, and 20 more developer resources.'
random_paper: 20
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 25.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anywhereroles-com/anywhereroles-com-2026-12-08T192347.png
security:
- kind: domain-security
  name: AnywhereRoles Domain Security
  slug: anywhereroles-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: AnywhereRoles Vulnerability Disclosure
  slug: anywhereroles-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search-jobs
  slug: anywhereroles-com-search_jobs
  url: https://artifacts.apis.io/anywhereroles-com/skills/anywhereroles-com-search_jobs.md
slug: anywhereroles-com
tags:
- Remote Jobs
- Job Search
- Aggregator
- Software-as-a-Service
- Productivity
website: https://anywhereroles.com/
---
