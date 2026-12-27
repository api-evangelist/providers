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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/macadamia/llms/macadamia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macadamia-llms.txt
- group: other
  href: https://artifacts.apis.io/macadamia/a2a/macadamia-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/macadamia-a2a.yml
- group: agent
  href: https://artifacts.apis.io/macadamia/well-known/macadamia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macadamia-well-known.yml
- group: other
  href: https://artifacts.apis.io/macadamia/hosts/macadamia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/macadamia-hosts.yml
- group: other
  href: https://artifacts.apis.io/macadamia/vendors/macadamia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/macadamia-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mintlify
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.macadamialabs.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.macadamialabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.macadamialabs.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/macadamia/security/macadamia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macadamia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macadamialabs.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://macadamialabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://macadamialabs.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.ycombinator.com/companies/macadamia/jobs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/macadamialabs/
- group: other
  title: ''
  type: X
  url: https://x.com/macadamialabs
created: '2026-12-23'
description: 'Macadamia (Macadamia Labs Inc., Y Combinator Winter 2025) builds AI agents for complex engineering projects, automating both engineering and business processes to remove low-leverage work. Its platform integrates with engineering data sources, technical documentation and third-party software tools, and serves customers in mechanical engineering, manufacturing and construction. It publishes no public API documentation: docs.macadamialabs.com serves an unmodified Mintlify starter template.'
image: https://macadamialabs.com/favicon.ico
layout: provider
modified: '2026-12-23'
name: Macadamia
nav: Providers
network: true
overview: 'Macadamia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Engineering, and Manufacturing.


  Macadamia''s developer surface includes getting-started guide, documentation, API reference, and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Macadamia Domain Security
  slug: macadamia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: macadamia
tags:
- Company
- Artificial Intelligence
- AI Agents
- Engineering
- Manufacturing
- Construction
- Mechanical Engineering
website: https://macadamialabs.com
---
