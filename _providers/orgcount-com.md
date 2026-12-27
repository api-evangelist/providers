---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides hires, departures, headcount and talent flow data.
  name: OrgCount API
  slug: orgcount-api
- baseURL: https://orgcount.com/api/v1
  baseurl_source: declared
  description: Hires, departures, team changes and talent flows for any organization.
  name: OrgCount API V1 API
  slug: orgcount-api-v1-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/orgcount-com/plans/orgcount-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orgcount-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orgcount-com/rules/orgcount-com-rules.yml
  title: ''
  type: Spectral
  url: rules/orgcount-com-rules.yml
- group: design
  href: https://artifacts.apis.io/orgcount-com/json-ld/orgcount-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orgcount-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/orgcount-com/vocabulary/orgcount-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orgcount-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/orgcount-com/data-model/orgcount-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orgcount-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/orgcount-com/cli/orgcount-com-cli.yml
  title: ''
  type: CLI
  url: cli/orgcount-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/orgcount-com/changelog/orgcount-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orgcount-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/orgcount-com/authentication/orgcount-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orgcount-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/orgcount-com/errors/orgcount-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orgcount-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orgcount-com/conformance/orgcount-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orgcount-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orgcount-com/llms/orgcount-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orgcount-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/orgcount-com/well-known/orgcount-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orgcount-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/orgcount-com/hosts/orgcount-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orgcount-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orgcount.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orgcount.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://orgcount.com/login
- group: company
  title: ''
  type: Blog
  url: https://orgcount.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://orgcount.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://orgcount.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/orgcount-com/security/orgcount-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orgcount-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orgcount.com/
- group: docs
  title: ''
  type: Documentation
  url: https://orgcount.com/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://orgcount.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://orgcount.com/contact
created: '2026-12-25'
description: OrgCount provides AI‑assisted analytics on company workforce dynamics, delivering monthly headcount, hires, departures, attrition and talent flow counts by department. Users can track growth or shrinkage trends for any organization with 50+ employees, set alerts, and explore detailed X‑ray visualizations of staffing changes over time.
jsonld:
- class_count: 1
  name: Orgcount Com Context
  property_count: 1
  slug: orgcount-com-context
layout: provider
modified: '2026-12-25'
name: OrgCount
nav: Providers
network: true
overview: 'OrgCount publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Company, Artificial Intelligence, Workforce, Analytics, and Human Resources.


  The OrgCount catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OrgCount''s developer surface includes CLI, changelog, authentication, engineering blog, getting-started guide, API reference, documentation, and 17 more developer resources.'
plans:
- name: OrgCount Plans Pricing
  plan_count: 4
  slug: orgcount-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: OrgCount API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: orgcount-com-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 18.8
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.5
    developer_ergonomics: 55.8
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OrgCount Authentication
  slug: orgcount-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OrgCount Domain Security
  slug: orgcount-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orgcount-com
tags:
- Company
- Artificial Intelligence
- Workforce
- Analytics
- Human Resources
website: https://orgcount.com/
---
