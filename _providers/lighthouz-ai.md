---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/lighthouz-ai/conformance/lighthouz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lighthouz-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/lighthouz-ai/hosts/lighthouz-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lighthouz-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/lighthouz-ai/integrations/lighthouz-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lighthouz-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/lighthouz-ai/packages/lighthouz-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/lighthouz-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lighthouz-ai/packages/lighthouz-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lighthouz-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/lighthouz-ai/security/lighthouz-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lighthouz-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lighthouz-ai/security/lighthouz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lighthouz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lighthouz.ai/
- group: company
  title: ''
  type: About
  url: https://lighthouz.ai/about
- group: operate
  title: ''
  type: Support
  url: https://lighthouz.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://lighthouz.ai/resources
- group: auth
  title: ''
  type: Security
  url: https://lighthouz.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lighthouz.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.lighthouz.ai/
created: '2026-12-23'
description: Lighthouz AI is a Y Combinator-backed AI back-office for freight brokerages. Its AI agents automate FTL and LTL freight bill processing and audit, rate verification, shipper invoicing, accounts receivable, payment status responses, disputes, and email and portal collections. It layers on top of existing TMS and ERP systems such as McLeod, MercuryGate, Oracle TMS, Turvo, QuickBooks and NetSuite rather than replacing them, and states it is SOC 2 Type II compliant. No public developer API or documentation is published on its site.
image: https://lighthouz.ai/assets/lighthouz-logo-full-pf4edH6c.png
layout: provider
modified: '2026-12-23'
name: Lighthouz AI
nav: Providers
network: true
overview: 'Lighthouz AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Logistics, and Freight.


  Lighthouz AI''s developer surface includes support, engineering blog, and 12 more developer resources.'
plans:
- name: Lighthouz AI Plans Pricing
  plan_count: 0
  slug: lighthouz-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Lighthouz AI Rate Limits
  slug: lighthouz-ai-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 12.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 9.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lighthouz AI Domain Security
  slug: lighthouz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lighthouz AI Vulnerability Disclosure
  slug: lighthouz-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: lighthouz-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Logistics
- Freight
- Accounts Receivable
- Collection
- Invoicing
website: https://lighthouz.ai/
---
