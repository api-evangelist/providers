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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: foodose Agentic Access
  operation_count: 2
  slug: foodose-co-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://www.foodose.co
  baseurl_source: declared
  description: The Foods API from foodose — 1 operation(s) for foods.
  name: foodose Foods API
  slug: foodose-co-foods-api
- baseURL: https://www.foodose.co
  baseurl_source: declared
  description: The Glp1 Target API from foodose — 1 operation(s) for glp1 target.
  name: foodose Glp1 Target API
  slug: foodose-co-glp1-target-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/foodose-co/capabilities/foodose-co-capability-edges.yml
  title: foodose Business Capability Map
  type: CapabilityMap
  url: capabilities/foodose-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/foodose-co/agentic-access/foodose-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foodose-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/foodose-co/rules/foodose-co-rules.yml
  title: ''
  type: Spectral
  url: rules/foodose-co-rules.yml
- group: agent
  href: https://artifacts.apis.io/foodose-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foodose-co/conformance/foodose-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foodose-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foodose-co/llms/foodose-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foodose-co-llms.txt
- group: other
  href: https://artifacts.apis.io/foodose-co/hosts/foodose-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foodose-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/foodose-co/vendors/foodose-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foodose-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foodose.co/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.foodose.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foodose.co/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.foodose.co/news
- group: auth
  href: https://artifacts.apis.io/foodose-co/security/foodose-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodose-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foodose.co/
created: '2026-11-08'
description: Foodose provides a free GLP-1 diet calculator and personalized meal plans for users of GLP‑1 receptor agonist medications such as Ozempic, Wegovy, Mounjaro, and Zepbound. The platform offers an iPhone app, adjusts nutrition targets for medication dose and menstrual cycle phases, and aims to help users manage weight, protein intake, and overall health while on these treatments.
image: https://www.foodose.co/opengraph-image?260f6ca1a06ea59e
layout: provider
modified: '2026-11-08'
name: foodose
nav: Providers
network: true
overview: 'foodose publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Foods API and Glp1 Target API. Tagged areas include Health, Nutrition, GLP-1, Calculator, and Meal Plans.


  The foodose catalog on APIs.io includes 1 Spectral governance ruleset.


  foodose''s developer surface includes support and 13 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: foodose API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: foodose-co-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 31.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 10.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/foodose-co/foodose-co-2026-12-08T210354.png
security:
- kind: domain-security
  name: foodose Domain Security
  slug: foodose-co-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: calculations
  slug: foodose-co-calculations
  url: https://artifacts.apis.io/foodose-co/skills/foodose-co-calculations.md
slug: foodose-co
tags:
- Health
- Nutrition
- GLP-1
- Calculator
- Meal Plans
website: https://www.foodose.co/
---
