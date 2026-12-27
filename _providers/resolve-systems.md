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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/resolve-systems/security/resolve-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolve-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resolve.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.resolve.io
- group: build
  title: ''
  type: Integrations
  url: https://resolve.io/capabilities/integrations
- group: company
  title: ''
  type: Blog
  url: https://resolve.io/blog
- group: agent
  href: https://artifacts.apis.io/resolve-systems/llms/resolve-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resolve-systems-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resolve.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resolve.io/legal/website-terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://resolve.io/request-demo
- group: commercial
  href: https://artifacts.apis.io/resolve-systems/terms/resolve-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/resolve-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/resolve-systems/privacy/resolve-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/resolve-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/resolve-systems/eligibility/resolve-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/resolve-systems-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/resolve-systems/ai-preferences/resolve-systems-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/resolve-systems-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/resolve-systems/data-license/resolve-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/resolve-systems-data-license.yml
created: '2026-07-17'
description: Resolve Systems (resolve.io) is an enterprise IT automation and AIOps platform that helps IT and operations teams automate incident resolution, service-desk workflows, and cross-domain remediation at scale. Its "Agentic Resolution Fabric" combines a Knowledge Agent (contextual answers across chat, portals, and collaboration tools), an Automation Agent (autonomous cross-domain workflows that remediate, configure, and orchestrate IT processes in real time), and Agent Assist (enriched diagnostics, related incidents, and next-best actions). Product lines include Resolve Actions, Actions Pro, Actions Express, and Barista, spanning IT process automation (ITPA), robotic process automation, and agentic service management. The company positions itself around cutting manual tickets by up to 90% and reports large aggregate customer savings. Resolve is a portfolio company of Insight Partners. This profile was enriched from public web sources; Resolve does not appear to publish a public,
  self-service developer API, OpenAPI definition, or open developer portal — integration and automation are delivered through the platform's connectors and customer-gated documentation.
image: https://resolve.io/favicon.ico
layout: provider
modified: '2026-07-20'
name: Resolve Systems
nav: Providers
network: true
overview: 'Resolve Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Automation, AIOps, IT Operations, and Automation.


  Resolve Systems'' developer surface includes documentation, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resolve-systems/resolve-systems-2026-09-02T153540.png
security:
- kind: domain-security
  name: Resolve Systems Domain Security
  slug: resolve-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resolve-systems
tags:
- Company
- IT Automation
- AIOps
- IT Operations
- Automation
- Orchestration
- Service Management
- AI Agents
- ITPA
website: https://resolve.io
---
