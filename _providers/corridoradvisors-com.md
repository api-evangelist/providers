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
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/corridoradvisors-com/plans/corridoradvisors-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corridoradvisors-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.corridoradvisors.com/
- group: design
  href: https://artifacts.apis.io/corridoradvisors-com/conformance/corridoradvisors-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corridoradvisors-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corridoradvisors-com/llms/corridoradvisors-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corridoradvisors-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/corridoradvisors-com/well-known/corridoradvisors-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corridoradvisors-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/corridoradvisors-com/hosts/corridoradvisors-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corridoradvisors-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corridoradvisors.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corridoradvisors.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://corridoradvisors.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://corridoradvisors.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.corridoradvisors.com/login
- group: other
  title: ''
  type: Leadership
  url: https://corridoradvisors.com/team
- group: company
  title: ''
  type: Blog
  url: https://corridoradvisors.com/blog
- group: auth
  href: https://artifacts.apis.io/corridoradvisors-com/security/corridoradvisors-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/corridoradvisors-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/corridoradvisors-com/security/corridoradvisors-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corridoradvisors-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corridoradvisors.com/
coverage:
  checked: '2026-12-15'
  detail: Provider's documentation pages are HTML rendered via Framer with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://corridoradvisors.com/form
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Corridor is an AI-native benefits brokerage that aims to make world‑class employee benefits accessible to every team. The platform leverages artificial intelligence to simplify benefits selection, enrollment, and administration, providing personalized recommendations and streamlined workflows for both employers and employees. Founded with backing from Bain Capital Ventures, Corridor focuses on modernizing the benefits experience through data‑driven insights and a user‑friendly interface.
image: https://framerusercontent.com/images/tVtiAYlXSUZu4pRKZW3PFtz6Y0.png
layout: provider
modified: '2026-12-14'
name: Corridor
nav: Providers
network: true
overview: 'Corridor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Benefits, Artificial Intelligence, Brokerage, and Human Resources.


  Corridor''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Corridor Plans Pricing
  plan_count: 1
  slug: corridoradvisors-com-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 18.8
      score: 23.3
      weight: 0.15
    base: 21.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.41
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 22.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Corridor Domain Security
  slug: corridoradvisors-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Corridor Trust Center
  slug: corridoradvisors-com-trust-center
  summary_line: SOC 2, HIPAA
slug: corridoradvisors-com
tags:
- Company
- Benefits
- Artificial Intelligence
- Brokerage
- Human Resources
website: https://corridoradvisors.com/
---
