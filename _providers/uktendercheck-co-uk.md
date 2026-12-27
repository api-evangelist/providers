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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: UK Tender Check Agentic Access
  operation_count: 5
  slug: uktendercheck-co-uk-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://uktendercheck.co.uk
  baseurl_source: declared
  description: Monthly API-plan access using a revocable workspace key.
  name: UK Tender Check Bearer API
  slug: uktendercheck-co-uk-bearer-api-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/uktendercheck-co-uk/agentic-access/uktendercheck-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uktendercheck-co-uk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/uktendercheck-co-uk/plans/uktendercheck-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uktendercheck-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uktendercheck-co-uk/rules/uktendercheck-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/uktendercheck-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/uktendercheck-co-uk/json-ld/uktendercheck-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uktendercheck-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/uktendercheck-co-uk/vocabulary/uktendercheck-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uktendercheck-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uktendercheck-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uktendercheck-co-uk/data-model/uktendercheck-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uktendercheck-co-uk-data-model.yml
- group: operate
  href: https://artifacts.apis.io/uktendercheck-co-uk/changelog/uktendercheck-co-uk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uktendercheck-co-uk-changelog.yml
- group: design
  href: https://artifacts.apis.io/uktendercheck-co-uk/errors/uktendercheck-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uktendercheck-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uktendercheck-co-uk/conformance/uktendercheck-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uktendercheck-co-uk-conformance.yml
- group: other
  href: https://artifacts.apis.io/uktendercheck-co-uk/hosts/uktendercheck-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uktendercheck-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/uktendercheck-co-uk/vendors/uktendercheck-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uktendercheck-co-uk-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://uktendercheck.co.uk/videos/getting-started
- group: auth
  href: https://artifacts.apis.io/uktendercheck-co-uk/authentication/uktendercheck-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uktendercheck-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/uktendercheck-co-uk/security/uktendercheck-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uktendercheck-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uktendercheck.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://uktendercheck.co.uk/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://uktendercheck.co.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uktendercheck.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uktendercheck.co.uk/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://uktendercheck.co.uk/status
- group: operate
  title: ''
  type: Changelog
  url: https://uktendercheck.co.uk/changelog
- group: operate
  title: ''
  type: Support
  url: https://uktendercheck.co.uk/support
created: '2026-11-27'
description: UK Tender Check is a tender qualification workspace that helps UK suppliers search official notices, check selected opportunities, and keep a reviewable bid-or-pass record. It aggregates official source data, provides clear evidence boundaries, and supports decision making without guaranteeing outcomes. Operated by ECOMMERCE ONLINE LTD, registered in the UK, the service offers alerts, pricing plans, and a methodology for evaluating tenders.
image: https://uktendercheck.co.uk/og-v2.png
json_schemas:
- name: BuyerIntelligenceResponse
  property_count: 2
  slug: uktendercheck-co-uk-buyer-intelligence-response
- name: FitAssessment
  property_count: 10
  slug: uktendercheck-co-uk-fit-assessment
- name: RenewalRadarProfile
  property_count: 6
  slug: uktendercheck-co-uk-renewal-radar-profile
- name: RenewalRadarResponse
  property_count: 2
  slug: uktendercheck-co-uk-renewal-radar-response
- name: SimilarAwardsResponse
  property_count: 2
  slug: uktendercheck-co-uk-similar-awards-response
- name: SupplierProfile
  property_count: 9
  slug: uktendercheck-co-uk-supplier-profile
jsonld:
- class_count: 15
  name: Uktendercheck Co Uk Context
  property_count: 64
  slug: uktendercheck-co-uk-context
layout: provider
modified: '2026-11-27'
name: UK Tender Check
nav: Providers
network: true
overview: 'UK Tender Check publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Bearer API. Tagged areas include Tender, Procurement, United Kingdom, Software-as-a-Service, and Marketplace.


  The UK Tender Check catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UK Tender Check''s developer surface includes changelog, getting-started guide, authentication, documentation, pricing, support, and 17 more developer resources.'
plans:
- name: UK Tender Check Plans Pricing
  plan_count: 5
  slug: uktendercheck-co-uk-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: UK Tender Check API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: uktendercheck-co-uk-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 39.0
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UK Tender Check Authentication
  slug: uktendercheck-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: UK Tender Check Domain Security
  slug: uktendercheck-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: uktendercheck-co-uk-assess-tender-fit
  slug: uktendercheck-co-uk-assess-tender-fit
  url: https://artifacts.apis.io/uktendercheck-co-uk/skills/uktendercheck-co-uk-assess-tender-fit.md
slug: uktendercheck-co-uk
tags:
- Tender
- Procurement
- United Kingdom
- Software-as-a-Service
- Marketplace
website: https://uktendercheck.co.uk/
---
