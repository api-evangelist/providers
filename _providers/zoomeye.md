---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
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
  score: 20.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ZoomEye Agentic Access
  operation_count: 2
  slug: zoomeye-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: ZoomEye.org API for cyberspace asset search and user quota inspection.
  name: ZoomEye API
  slug: zoomeye-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/zoomeye/agentic-access/zoomeye-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoomeye-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zoomeye/plans/zoomeye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoomeye-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zoomeye/rules/zoomeye-rules.yml
  title: ''
  type: Spectral
  url: rules/zoomeye-rules.yml
- group: agent
  href: https://artifacts.apis.io/zoomeye/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://www.zoomeye.ai/doc
- group: design
  href: https://artifacts.apis.io/zoomeye/conformance/zoomeye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoomeye-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoomeye/llms/zoomeye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoomeye-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoomeye/well-known/zoomeye-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoomeye-www-security.txt
- group: auth
  href: https://artifacts.apis.io/zoomeye/well-known/zoomeye-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoomeye-security.txt
- group: agent
  href: https://artifacts.apis.io/zoomeye/well-known/zoomeye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoomeye-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoomeye/hosts/zoomeye-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoomeye-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoomeye-ai
- group: auth
  href: https://artifacts.apis.io/zoomeye/authentication/zoomeye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoomeye-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoomeye/security/zoomeye-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoomeye-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoomeye/security/zoomeye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoomeye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoomeye.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoomeye.ai/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://www.zoomeye.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoomeye.ai/llms/pricing.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoomeye.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoomeye.ai/privacy
created: '2026-11-16'
description: ZoomEye is an advanced cyberspace search engine developed and maintained by KnownSec Hong Kong. It maps the global internet, providing detailed information on devices, services, and vulnerabilities. Users can search IPv4/IPv6 addresses and domain names, retrieve port and protocol data, and access analytics on cyber assets. ZoomEye supports security research, threat intelligence, and enterprise risk assessment with extensive datasets and real‑time scanning capabilities.
image: https://www.zoomeye.ai/static/images/logo.horizon.svg
layout: provider
modified: '2026-11-16'
name: ZoomEye
nav: Providers
network: true
overview: 'ZoomEye is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Search Engines, and Asset Discovery.


  The ZoomEye catalog on APIs.io includes 1 Spectral governance ruleset.


  ZoomEye''s developer surface includes authentication, documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: ZoomEye Plans Pricing
  plan_count: 5
  slug: zoomeye-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: ZoomEye API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: zoomeye-rules
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 24.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.54
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 25.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ZoomEye Authentication
  slug: zoomeye-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ZoomEye Domain Security
  slug: zoomeye-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ZoomEye Vulnerability Disclosure
  slug: zoomeye-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: search-assets
  slug: zoomeye-search-assets
  url: https://artifacts.apis.io/zoomeye/skills/zoomeye-search-assets.md
slug: zoomeye
tags:
- Company
- Cybersecurity
- Search Engines
- Asset Discovery
website: https://www.zoomeye.ai/
---
