---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: NewSpace Market Agentic Access
  operation_count: 9
  slug: newspacemarket-com-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://newspacemarket.com/wp-json
  baseurl_source: declared
  description: Machine-readable component data API for spacecraft components.
  name: NewSpace Market MRD API
  slug: newspace-market-mrd-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/newspacemarket-com/agentic-access/newspacemarket-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/newspacemarket-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/newspacemarket-com/plans/newspacemarket-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newspacemarket-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/newspacemarket-com/rules/newspacemarket-com-rules.yml
  title: ''
  type: Spectral
  url: rules/newspacemarket-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/newspacemarket-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/newspacemarket-com/conformance/newspacemarket-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newspacemarket-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/newspacemarket-com/llms/newspacemarket-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newspacemarket-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/newspacemarket-com/well-known/newspacemarket-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newspacemarket-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/newspacemarket-com/hosts/newspacemarket-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newspacemarket-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newspacemarket.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newspacemarket.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://newspacemarket.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://newspacemarket.com/login/
- group: docs
  title: ''
  type: Documentation
  url: https://newspacemarket.com/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://newspacemarket.com/developers/
- group: operate
  title: ''
  type: ChangeLog
  url: https://newspacemarket.com/whats-new/
- group: docs
  title: ''
  type: APIReference
  url: https://newspacemarket.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/newspacemarket-com/security/newspacemarket-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newspacemarket-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newspacemarket.com/
created: '2026-11-19'
description: NewSpace Market is an independent global marketplace for satellite launch services, connecting spacecraft owners with launch providers. It offers tools to browse launch windows, compare providers, request quotes, and list companies at no charge, facilitating B2B transactions in the small satellite sector.
image: https://newspacemarket.com/wp-content/uploads/og-nsm-1200x630.jpg
layout: provider
modified: '2026-11-19'
name: NewSpace Market
nav: Providers
network: true
overview: 'NewSpace Market is listed with 1 API on the [APIs.io](https://apis.io/) network: MRD API. Tagged areas include Launch Services, Rideshare, Satellite marketplace, Orbital access, and Spacecraft integration.


  The NewSpace Market catalog on APIs.io includes 1 Spectral governance ruleset.


  NewSpace Market''s developer surface includes pricing, documentation, changelog, API reference, and 14 more developer resources.'
plans:
- name: NewSpace Market Plans Pricing
  plan_count: 2
  slug: newspacemarket-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: NewSpace Market API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: newspacemarket-com-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 38.0
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 37.8
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: NewSpace Market Domain Security
  slug: newspacemarket-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: newspacemarket-com-design-stack
  slug: newspacemarket-com-design-stack
  url: https://artifacts.apis.io/newspacemarket-com/skills/newspacemarket-com-design-stack.md
slug: newspacemarket-com
tags:
- Launch Services
- Rideshare
- Satellite marketplace
- Orbital access
- Spacecraft integration
- Launch providers
- Satellite hardware
website: https://newspacemarket.com/
---
