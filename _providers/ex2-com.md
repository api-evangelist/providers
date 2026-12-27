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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ex2-com Agentic Access
  operation_count: 8
  slug: ex2-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://www.ex2.com
  baseurl_source: declared
  description: The Compare API from ex2-com — 1 operation(s) for compare.
  name: ex2-com Compare API
  phrasing_intents:
  - id: comparePlans
    intent: Compare plans side by side
    question: How does the green power plan compare with the green expert plan?
  phrasing_ops: 1
  slug: ex2-com-compare-api
- baseURL: https://www.ex2.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Domains API from ex2-com — 2 operation(s) for domains.
  name: ex2-com Domains API
  phrasing_intents:
  - id: getDomainPricing
    intent: Get one-year domain prices
    question: How much does it cost to register a .com domain for a year?
  - id: checkDomainAvailability
    intent: Check a domain name's availability
    question: Is my desired domain name still available to register?
  phrasing_ops: 2
  slug: ex2-com-domains-api
- baseURL: https://www.ex2.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Ex2 Catalogue API API from ex2-com — 1 operation(s) for ex2 catalogue api.
  name: ex2-com Ex2 Catalogue API
  phrasing_intents:
  - id: getApiIndex
    intent: List the API's endpoints and product lines
    question: Which endpoints does the v1 API expose?
  phrasing_ops: 1
  slug: ex2-com-ex2-catalogue-api-api
- baseURL: https://www.ex2.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Migration API from ex2-com — 1 operation(s) for migration.
  name: ex2-com Migration API
  phrasing_intents:
  - id: quoteMigration
    intent: Get a quote for moving a site to Ex2
    question: How much does it cost to move my site to Ex2?
  phrasing_ops: 1
  slug: ex2-com-migration-api
- baseURL: https://www.ex2.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Plans API from ex2-com — 2 operation(s) for plans.
  name: ex2-com Plans API
  phrasing_intents:
  - id: listPlans
    intent: List plans and prices
    question: What plans and prices are available in my currency?
  - id: getPlan
    intent: Get a plan's full specification
    question: What does a particular plan include, with its full specification table?
  phrasing_ops: 2
  slug: ex2-com-plans-api
- baseURL: https://www.ex2.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Status API from ex2-com — 1 operation(s) for status.
  name: ex2-com Status API
  phrasing_intents:
  - id: getStatus
    intent: Check the status of the catalogue API and account actions
    question: Is the catalogue API up right now?
  phrasing_ops: 1
  slug: ex2-com-status-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/ex2-com/mcp/ex2-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/ex2-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ex2-com/agentic-access/ex2-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ex2-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ex2-com/plans/ex2-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ex2-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ex2-com/rules/ex2-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ex2-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ex2-com/json-ld/ex2-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ex2-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ex2-com/vocabulary/ex2-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ex2-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ex2-com/data-model/ex2-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ex2-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ex2-com/security/ex2-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ex2-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ex2-com/errors/ex2-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ex2-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ex2-com/conformance/ex2-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ex2-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ex2-com/llms/ex2-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ex2-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ex2-com/well-known/ex2-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ex2-com-security.txt
- group: auth
  href: https://artifacts.apis.io/ex2-com/well-known/ex2-com-ex2-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ex2-com-ex2-security.txt
- group: auth
  href: https://artifacts.apis.io/ex2-com/well-known/ex2-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ex2-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/ex2-com/well-known/ex2-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ex2-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ex2-com/hosts/ex2-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ex2-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ex2-com/vendors/ex2-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ex2-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ex2.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.ex2.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ex2.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://www.ex2.com/clients/register.php?language=french
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ex2.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ex2.com/en/category/getting-started-1yzqndm/
- group: docs
  title: ''
  type: Documentation
  url: https://help.ex2.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.ex2.com/developers
- group: auth
  href: https://artifacts.apis.io/ex2-com/security/ex2-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ex2-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ex2-com/security/ex2-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ex2-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ex2.com/
- group: commercial
  href: https://artifacts.apis.io/ex2-com/terms/ex2-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ex2-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ex2-com/privacy/ex2-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ex2-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ex2-com/eligibility/ex2-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ex2-com-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.ex2.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Ex2 provides low‑carbon web hosting services from Quebec, offering shared hosting, VPS, domain registration and 24/7 multilingual support. Their platform emphasizes sustainability, estimating about 15 kg CO₂e per server per month. The company serves French and English customers, with localized sites and a focus on environmentally friendly hosting solutions.
finops:
- has_sources: true
  method: derived
  name: ex2-com Finops
  primary_unit: subscription
  service_category: ''
  slug: ex2-com-finops
  template: false
image: https://www.ex2.com/assets/img/og-image.png
json_schemas:
- name: Comparison
  property_count: 4
  slug: ex2-com-comparison
- name: DomainAvailability
  property_count: 10
  slug: ex2-com-domain-availability
- name: DomainPricing
  property_count: 4
  slug: ex2-com-domain-pricing
- name: Index
  property_count: 9
  slug: ex2-com-index
- name: Migration
  property_count: 15
  slug: ex2-com-migration
- name: PlanDetail
  property_count: 3
  slug: ex2-com-plan-detail
- name: PlanList
  property_count: 3
  slug: ex2-com-plan-list
- name: Status
  property_count: 4
  slug: ex2-com-status
jsonld:
- class_count: 13
  name: Ex2 Com Context
  property_count: 63
  slug: ex2-com-context
layout: provider
modified: '2026-10-30'
name: ex2-com
nav: Providers
network: true
overview: 'ex2-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Compare API, Domains API, Ex2 Catalogue API, and 3 more. Tagged areas include Hosting, Sustainability, Web Hosting, Quebec, and Green Tech.


  The ex2-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ex2-com''s developer surface includes support, signup flow, getting-started guide, documentation, API reference, and 27 more developer resources.'
plans:
- name: ex2-com Plans Pricing
  plan_count: 14
  slug: ex2-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: ex2-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: ex2-com-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 53.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.83
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 38.8
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ex2-com/ex2-com-2026-11-03T131725.png
security:
- kind: domain-security
  name: ex2-com Domain Security
  slug: ex2-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ex2-com Vulnerability Disclosure
  slug: ex2-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ex2-com
tags:
- Hosting
- Sustainability
- Web Hosting
- Quebec
- Green Tech
website: https://ex2.com/
---
