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
- description: Moonchild AI developer platform for MCP integration and design automation.
  name: Moonchild API
  slug: moonchild-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/moonchild/plans/moonchild-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moonchild-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/moonchild/llms/moonchild-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonchild-llms.txt
- group: auth
  href: https://artifacts.apis.io/moonchild/well-known/moonchild-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moonchild-help-security.txt
- group: agent
  href: https://artifacts.apis.io/moonchild/well-known/moonchild-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moonchild-well-known.yml
- group: other
  href: https://artifacts.apis.io/moonchild/hosts/moonchild-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moonchild-hosts.yml
- group: other
  href: https://artifacts.apis.io/moonchild/vendors/moonchild-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moonchild-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moonchild.ai/terms_of_service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moonchild.ai/privacy_policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://moonchild.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://moonchild.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://moonchild.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.moonchild.ai/
- group: auth
  href: https://artifacts.apis.io/moonchild/security/moonchild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonchild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moonchild.ai
- group: commercial
  href: https://artifacts.apis.io/moonchild/terms/moonchild-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moonchild-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moonchild/privacy/moonchild-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moonchild-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moonchild/eligibility/moonchild-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moonchild-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moonchild/ai-preferences/moonchild-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moonchild-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moonchild/data-license/moonchild-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moonchild-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: unreachable
    url: https://api.moonchild.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Moonchild AI provides a chat‑based design assistant that transforms product requirement documents into production‑ready UI screens. By leveraging AI, it helps product managers, designers, and developers accelerate design workflows, generate prototypes, and export code directly from design systems. The platform offers a web interface, Discord community, and studio tools for collaborative design, aiming to close the gap between product vision and implementation without scaling design teams.
layout: provider
modified: '2026-10-29'
name: Moonchild
nav: Providers
network: true
overview: 'Moonchild is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Design, Product, Collaboration, and Automation.


  Moonchild''s developer surface includes pricing, engineering blog, documentation, and 16 more developer resources.'
plans:
- name: Moonchild Plans Pricing
  plan_count: 4
  slug: moonchild-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.91
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 23.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moonchild/moonchild-2026-11-03T135841.png
security:
- kind: domain-security
  name: Moonchild Domain Security
  slug: moonchild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moonchild
tags:
- Artificial Intelligence
- Design
- Product
- Collaboration
- Automation
- Platform
website: https://www.moonchild.ai
---
