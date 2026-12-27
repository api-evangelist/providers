---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Spawnpoint platform as described in the Getting Started documentation.
  name: Spawnpoint API
  slug: spawnpoint-api
- description: 'Spawnpoint API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Spawnpoint API
  slug: getspawnpoint-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/getspawnpoint-com/plans/getspawnpoint-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getspawnpoint-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getspawnpoint-com/rules/getspawnpoint-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getspawnpoint-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getspawnpoint-com/vocabulary/getspawnpoint-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getspawnpoint-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://getspawnpoint.com/security.html
- group: auth
  href: https://artifacts.apis.io/getspawnpoint-com/authentication/getspawnpoint-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getspawnpoint-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getspawnpoint-com/conformance/getspawnpoint-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getspawnpoint-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getspawnpoint-com/llms/getspawnpoint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getspawnpoint-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getspawnpoint-com/well-known/getspawnpoint-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getspawnpoint-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getspawnpoint-com/well-known/getspawnpoint-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getspawnpoint-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getspawnpoint-com/hosts/getspawnpoint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getspawnpoint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getspawnpoint-com/vendors/getspawnpoint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getspawnpoint-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getspawnpoint.com/terms.html
- group: start
  title: ''
  type: Sandbox
  url: https://app.getspawnpoint.com/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getspawnpoint.com/privacy.html
- group: auth
  href: https://artifacts.apis.io/getspawnpoint-com/security/getspawnpoint-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getspawnpoint-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getspawnpoint-com/security/getspawnpoint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getspawnpoint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getspawnpoint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getspawnpoint.com/getting-started.html
- group: commercial
  title: ''
  type: Pricing
  url: https://getspawnpoint.com/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://getspawnpoint.com/blog/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are static HTML with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://getspawnpoint.com/getting-started.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Spawnpoint provides AI‑enabled tools that let teams build and launch applications with a single sentence. It offers open‑source AI models, payment integration, custom domains, and private links by default, supporting Claude Code, Codex, Cursor and more. The platform serves as a launchpad for AI‑driven businesses, emphasizing ease of use and rapid deployment.
image: https://getspawnpoint.com/og.png?v=9
layout: provider
modified: '2026-11-10'
name: Spawnpoint
nav: Providers
network: true
overview: 'Spawnpoint is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Developer Tools, Software-as-a-Service, and Automation.


  The Spawnpoint catalog on APIs.io includes 1 Spectral governance ruleset.


  Spawnpoint''s developer surface includes authentication, sandbox, documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: Spawnpoint Plans Pricing
  plan_count: 3
  slug: getspawnpoint-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Spawnpoint API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: getspawnpoint-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 30.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.69
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 32.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getspawnpoint-com/getspawnpoint-com-2026-12-08T212218.png
security:
- kind: authentication
  name: Spawnpoint Authentication
  slug: getspawnpoint-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Spawnpoint Domain Security
  slug: getspawnpoint-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Spawnpoint Vulnerability Disclosure
  slug: getspawnpoint-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getspawnpoint-com
tags:
- Artificial Intelligence
- Platform
- Developer Tools
- Software-as-a-Service
- Automation
website: https://getspawnpoint.com/
---
