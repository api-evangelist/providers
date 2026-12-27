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
  href: https://artifacts.apis.io/dataland/conformance/dataland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dataland-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dataland/llms/dataland-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dataland-llms.txt
- group: other
  href: https://artifacts.apis.io/dataland/hosts/dataland-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataland-hosts.yml
- group: build
  href: https://artifacts.apis.io/dataland/integrations/dataland-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dataland-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dataland/vendors/dataland-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dataland-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dataland/security/dataland-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dataland-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dataland/security/dataland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataland-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dataland.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dataland.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dataland.io/terms
- group: auth
  title: ''
  type: Security
  url: https://dataland.io/security
- group: company
  title: ''
  type: Careers
  url: https://www.workatastartup.com/companies/dataland
created: '2026-12-15'
description: Dataland builds custom AI agents for complex customer support, resolving a company's hardest support cases the way its best human agents do. It studies resolved tickets, internal tools and policies to build a dedicated CX model for each customer, runs the agent on live cases (including computer use inside internal admin tools that have no API) and continuously evaluates and updates the model. Dataland is a Y Combinator company (Summer 2020) based in New York City and states it is SOC 2 Type II compliant.
image: https://dataland.io/assets/og-image.png
layout: provider
modified: '2026-12-15'
name: Dataland
nav: Providers
network: true
overview: Dataland is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Service, and Customer Experience.
plans:
- name: Dataland Plans Pricing
  plan_count: 0
  slug: dataland-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Dataland Rate Limits
  slug: dataland-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dataland Domain Security
  slug: dataland-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Dataland Vulnerability Disclosure
  slug: dataland-vulnerability-disclosure
  summary_line: no policy recorded
slug: dataland
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Service
- Customer Experience
- Automation
- Y Combinator
website: https://dataland.io
---
