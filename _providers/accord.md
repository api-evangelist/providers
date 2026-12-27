---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/accord/plans/accord-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accord-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accord/rate-limits/accord-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accord-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/accord/finops/accord-finops.yml
  title: ''
  type: FinOps
  url: finops/accord-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accordproject
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/accordproject
- group: company
  title: ''
  type: Website
  url: https://www.accord-mortgages.co.uk/
- group: start
  title: ''
  type: Login
  url: https://www.accord-mortgages.co.uk/intermediary-login
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/accordproject/apap/blob/7ab96f901f9aa972383792c93467cd6415418577/.spectral.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/accordproject/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/accordproject/virtual-agent-org
created: '2026-05-05'
description: A UK-based financial services company operating within the Allianz group, providing insurance and financial products to retail and business customers across the United Kingdom.
features:
- description: Online sourcing of Accord mortgage products by authorized intermediaries through the broker portal.
  name: Intermediary Mortgage Sourcing
- description: Broker-portal-driven Decision in Principle (DIP) for borrower mortgage applications.
  name: Decision in Principle
- description: Online submission and tracking of full mortgage applications by intermediaries.
  name: Application Submission
- description: Existing-customer product transfer and rate-switch workflows handled through the broker portal.
  name: Product Switching
finops:
- has_sources: true
  method: generated
  name: Accord Finops
  primary_unit: ''
  service_category: Financial Services / Mortgages
  slug: accord-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accord.png
integrations:
- description: Twenty7Tec sourcing platform is a primary integration channel for broker mortgage sourcing.
  name: Twenty7Tec
- description: Iress sourcing platform connects intermediaries to Accord mortgage products.
  name: Iress
- description: Mortgage Brain sourcing and CRM platform integrates with Accord for intermediary distribution.
  name: Mortgage Brain
- description: Accord Mortgages is the intermediary-only lender of the Yorkshire Building Society Group.
  name: Yorkshire Building Society
layout: provider
modified: '2026-05-16'
name: Accord
nav: Providers
network: true
overview: 'Accord is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Insurance, United Kingdom, and Mortgage.


  The Accord catalog on APIs.io includes 1 Spectral governance ruleset.


  Accord''s developer surface includes authentication and 9 more developer resources.'
plans:
- name: Accord Plans Pricing
  plan_count: 1
  slug: accord-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Accord Rate Limits
  slug: accord-rate-limits
rules:
- authorship: provider
  effective_rule_count: 0
  extends:
  - '@ibm-cloud/openapi-ruleset'
  name: Accord — apap rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: accord-apap-spectral-rules
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 16.6
      score: 9.6
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 21.0
    catalog_earned_first_party: 0.0
    catalog_gap: 94.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 30.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: accord
tags:
- Financial Services
- Insurance
- United Kingdom
- Mortgage
use_cases:
- description: Authorized intermediaries originating residential and buy-to-let mortgages on behalf of UK borrowers.
  name: Broker-Originated Mortgages
- description: Comparing and selecting Accord mortgage products through broker sourcing systems.
  name: Mortgage Product Sourcing
- description: Existing-borrower product transfers managed through Accord's intermediary channel.
  name: Customer Retention
website: https://www.accord-mortgages.co.uk/
---
