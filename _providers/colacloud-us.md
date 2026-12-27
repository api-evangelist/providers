---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: COLA Cloud Agentic Access
  operation_count: 1
  slug: colacloud-us-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://app.colacloud.us/api/v1
  baseurl_source: declared
  description: Certificate of Label Approval operations
  name: COLA Cloud COLAs API
  slug: colacloud-us-colas-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/colacloud-us/capabilities/colacloud-us-capability-edges.yml
  title: COLA Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/colacloud-us-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/colacloud-us/agentic-access/colacloud-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/colacloud-us-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/colacloud-us/plans/colacloud-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/colacloud-us-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/colacloud-us/rules/colacloud-us-rules.yml
  title: ''
  type: Spectral
  url: rules/colacloud-us-rules.yml
- group: design
  href: https://artifacts.apis.io/colacloud-us/vocabulary/colacloud-us-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/colacloud-us-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/colacloud-us/cli/colacloud-us-cli.yml
  title: ''
  type: CLI
  url: cli/colacloud-us-cli.yml
- group: auth
  href: https://artifacts.apis.io/colacloud-us/authentication/colacloud-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/colacloud-us-authentication.yml
- group: design
  href: https://artifacts.apis.io/colacloud-us/conformance/colacloud-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/colacloud-us-conformance.yml
- group: agent
  href: https://artifacts.apis.io/colacloud-us/llms/colacloud-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/colacloud-us-llms.txt
- group: other
  href: https://artifacts.apis.io/colacloud-us/a2a/colacloud-us-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/colacloud-us-a2a.yml
- group: agent
  href: https://artifacts.apis.io/colacloud-us/well-known/colacloud-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/colacloud-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/colacloud-us/hosts/colacloud-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/colacloud-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/colacloud-us/vendors/colacloud-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/colacloud-us-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://colacloud.us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://colacloud.us/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://colacloud.us/pricing
- group: start
  title: ''
  type: Login
  url: https://app.colacloud.us/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cola-cloud-us
- group: company
  title: ''
  type: Blog
  url: https://colacloud.us/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.colacloud.us/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.colacloud.us/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.colacloud.us/api-reference/colas/search-colas
- group: auth
  href: https://artifacts.apis.io/colacloud-us/security/colacloud-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/colacloud-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://colacloud.us/
- group: commercial
  href: https://artifacts.apis.io/colacloud-us/terms/colacloud-us-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/colacloud-us-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/colacloud-us/privacy/colacloud-us-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/colacloud-us-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/colacloud-us/eligibility/colacloud-us-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/colacloud-us-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/colacloud-us/ai-preferences/colacloud-us-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/colacloud-us-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/colacloud-us/data-license/colacloud-us-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/colacloud-us-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.colacloud.us/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.colacloud.us/.well-known/skills/index.json
created: '2026-11-04'
description: COLA Cloud provides searchable, enriched data on public alcohol label approvals from the U.S. Alcohol and Tobacco Tax and Trade Bureau (TTB). It aggregates millions of label records into an API, MCP, and data warehouse, enabling developers to query label information, integrate it into applications, and build compliance or analytics solutions. The platform offers a public web interface and programmatic access to facilitate product data discovery and regulatory compliance.
finops:
- has_sources: true
  method: derived
  name: COLA Cloud Finops
  primary_unit: seat
  service_category: ''
  slug: colacloud-us-finops
  template: false
image: https://colacloud.us/static/images/marketing/cola-cloud-link-preview-202607.png
json_schemas:
- name: AvaDetail
  property_count: 14
  slug: colacloud-us-ava-detail
- name: AvaSummary
  property_count: 7
  slug: colacloud-us-ava-summary
- name: ColaDetail
  property_count: 51
  slug: colacloud-us-cola-detail
- name: ColaSummary
  property_count: 12
  slug: colacloud-us-cola-summary
- name: FormulaProcessingTime
  property_count: 6
  slug: colacloud-us-formula-processing-time
- name: ProductionReport
  property_count: 12
  slug: colacloud-us-production-report
jsonld:
- class_count: 20
  name: Colacloud Us Context
  property_count: 119
  slug: colacloud-us-context
layout: provider
modified: '2026-11-04'
name: COLA Cloud
nav: Providers
network: true
overview: 'COLA Cloud publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: COLAs API. Tagged areas include Company, Data, Alcohol, Compliance, and Open Data.


  The COLA Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  COLA Cloud''s developer surface includes CLI, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 24 more developer resources.'
plans:
- name: COLA Cloud Plans Pricing
  plan_count: 3
  slug: colacloud-us-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 9
  name: COLA Cloud Rate Limits
  slug: colacloud-us-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: COLA Cloud API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: colacloud-us-rules
scopes:
- name: COLA Cloud Scopes
  scope_count: 5
  slug: colacloud-us-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 13.3
      score: 31.3
      weight: 0.15
    base: 58.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.07
  coverage:
    artifact_dirs: 44
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 56.8
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: COLA Cloud Authentication
  slug: colacloud-us-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: COLA Cloud Domain Security
  slug: colacloud-us-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: barcode-lookup
  slug: colacloud-us-barcode-lookup
  url: https://artifacts.apis.io/colacloud-us/skills/colacloud-us-barcode-lookup.md
- name: check-plan-and-usage
  slug: colacloud-us-check-plan-and-usage
  url: https://artifacts.apis.io/colacloud-us/skills/colacloud-us-check-plan-and-usage.md
- name: permittee-research
  slug: colacloud-us-permittee-research
  url: https://artifacts.apis.io/colacloud-us/skills/colacloud-us-permittee-research.md
- name: saved-search-alerts
  slug: colacloud-us-saved-search-alerts
  url: https://artifacts.apis.io/colacloud-us/skills/colacloud-us-saved-search-alerts.md
- name: search-label-approvals
  slug: colacloud-us-search-label-approvals
  url: https://artifacts.apis.io/colacloud-us/skills/colacloud-us-search-label-approvals.md
- name: ttb-reference-data
  slug: colacloud-us-ttb-reference-data
  url: https://artifacts.apis.io/colacloud-us/skills/colacloud-us-ttb-reference-data.md
slug: colacloud-us
tags:
- Company
- Data
- Alcohol
- Compliance
- Open Data
website: https://colacloud.us/
---
