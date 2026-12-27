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
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: quarter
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Mentra smart glasses platform
  name: Mentra GraphQL API
  slug: mentra-graphql-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/mentra/cli/mentra-cli.yml
  title: ''
  type: CLI
  url: cli/mentra-cli.yml
- group: agent
  href: https://artifacts.apis.io/mentra/llms/mentra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mentra-llms.txt
- group: other
  href: https://artifacts.apis.io/mentra/a2a/mentra-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mentra-a2a.yml
- group: auth
  href: https://artifacts.apis.io/mentra/well-known/mentra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mentra-security.txt
- group: agent
  href: https://artifacts.apis.io/mentra/well-known/mentra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mentra-well-known.yml
- group: other
  href: https://artifacts.apis.io/mentra/hosts/mentra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mentra-hosts.yml
- group: other
  href: https://artifacts.apis.io/mentra/vendors/mentra-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mentra-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mentraglass.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://mentraglass.com/support
- group: auth
  title: ''
  type: Security
  url: https://mentraglass.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mentraglass.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://mentraglass.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://mentraglass.com/blogs/blog/smart-glasses-for-people-who-work-with-their-hands
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mentraglass.com/app-devs/getting-started/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mentra.glass/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mentraglass.com/
- group: auth
  href: https://artifacts.apis.io/mentra/security/mentra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mentra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mentra/security/mentra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mentra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mentraglass.com
created: '2026-12-21'
description: Mentra provides an open smart glasses platform designed for field technicians, offering hands‑free video calls via Microsoft Teams, automatic documentation, and a robust hardware ecosystem. The solution aims to improve on‑site efficiency, safety, and data capture for enterprises across industries, with a focus on real‑time collaboration and AI‑enhanced workflows.
image: https://mentraglass.com/assets/og_graph_image.png
layout: provider
modified: '2026-12-21'
name: Mentra
nav: Providers
network: true
overview: 'Mentra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Glasses, Field Technician, Collaboration, and Artificial Intelligence.


  Mentra''s developer surface includes CLI, support, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 85.7
    operational_transparency: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mentra Domain Security
  slug: mentra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Mentra Vulnerability Disclosure
  slug: mentra-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mentra
tags:
- Company
- Smart Glasses
- Field Technician
- Collaboration
- Artificial Intelligence
website: https://mentraglass.com
---
