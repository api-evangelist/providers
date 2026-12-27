---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Peliqan Webhooks
  slug: peliqan-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/peliqan/plans/peliqan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peliqan-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peliqan/asyncapi/peliqan-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/peliqan-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/peliqan/authentication/peliqan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peliqan-authentication.yml
- group: agent
  href: https://artifacts.apis.io/peliqan/llms/peliqan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peliqan-llms.txt
- group: other
  href: https://artifacts.apis.io/peliqan/a2a/peliqan-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/peliqan-a2a.yml
- group: agent
  href: https://artifacts.apis.io/peliqan/well-known/peliqan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peliqan-well-known.yml
- group: other
  href: https://artifacts.apis.io/peliqan/hosts/peliqan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peliqan-hosts.yml
- group: other
  href: https://artifacts.apis.io/peliqan/vendors/peliqan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peliqan-vendors.yml
- group: build
  href: https://artifacts.apis.io/peliqan/packages/peliqan-packages.yml
  title: ''
  type: SDKs
  url: packages/peliqan-packages.yml
- group: build
  href: https://artifacts.apis.io/peliqan/packages/peliqan-packages.yml
  title: ''
  type: Packages
  url: packages/peliqan-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peliqan.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.peliqan.io/
- group: auth
  title: ''
  type: Security
  url: https://peliqan.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peliqan.io/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.peliqan.io/adminpulse-getting-started-in-peliqan
- group: auth
  href: https://artifacts.apis.io/peliqan/security/peliqan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peliqan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peliqan.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.peliqan.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://peliqan.io/platform/
- group: commercial
  title: ''
  type: Pricing
  url: https://peliqan.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.eu.peliqan.io/signup
- group: company
  title: ''
  type: Blog
  url: https://peliqan.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.peliqan.io/contact-support
- group: operate
  title: ''
  type: Roadmap
  url: https://help.peliqan.io/feature-list-roadmap-and-architecture
- group: other
  href: https://artifacts.apis.io/peliqan/privacy/peliqan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peliqan-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.peliqan.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://help.peliqan.io/.well-known/skills/index.json
created: '2026-10-21'
description: Peliqan provides an AI‑first data platform that unifies data ingestion, transformation, and reverse‑ETL across 300+ connectors. It offers a governed data warehouse with built‑in SQL, low‑code Python, and AI‑driven query capabilities, enabling secure MCP server access for AI agents. The platform emphasizes security with SOC 2, ISO 27001, and GDPR compliance, targeting enterprises seeking trustworthy, governed data for BI and AI workloads.
image: https://peliqan.io/wp-content/uploads/2026/06/Group-1000008957-1.webp
layout: provider
modified: '2026-10-21'
name: Peliqan
nav: Providers
network: true
overview: 'Peliqan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Platform, Artificial Intelligence, ETL, and Reverse ETL.


  The Peliqan catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Peliqan''s developer surface includes authentication, getting-started guide, documentation, pricing, signup flow, engineering blog, support, and 20 more developer resources.'
plans:
- name: Peliqan Plans Pricing
  plan_count: 7
  slug: peliqan-plans-pricing
random_paper: 26
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 43.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.04
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 62.1
    discoverability: 55.4
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peliqan/peliqan-2026-11-03T141056.png
security:
- kind: authentication
  name: Peliqan Authentication
  slug: peliqan-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Peliqan Domain Security
  slug: peliqan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peliqan
tags:
- Company
- Data Platform
- Artificial Intelligence
- ETL
- Reverse ETL
website: https://peliqan.io/
---
