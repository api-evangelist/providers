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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: PageCritic Agentic Access
  operation_count: 7
  slug: pagecritic-app-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://pagecritic.app
  baseurl_source: declared
  description: The Audit API from PageCritic — 2 operation(s) for audit.
  name: PageCritic Audit API
  slug: pagecritic-app-audit-api
- baseURL: https://pagecritic.app
  baseurl_source: declared
  description: The Credits API from PageCritic — 1 operation(s) for credits.
  name: PageCritic Credits API
  slug: pagecritic-app-credits-api
- baseURL: https://pagecritic.app
  baseurl_source: declared
  description: The Keys API from PageCritic — 2 operation(s) for keys.
  name: PageCritic Keys API
  slug: pagecritic-app-keys-api
- baseURL: https://pagecritic.app
  baseurl_source: declared
  description: The Readiness API from PageCritic — 1 operation(s) for readiness.
  name: PageCritic Readiness API
  slug: pagecritic-app-readiness-api
- baseURL: https://pagecritic.app
  baseurl_source: declared
  description: The Recheck API from PageCritic — 1 operation(s) for recheck.
  name: PageCritic Recheck API
  slug: pagecritic-app-recheck-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/pagecritic-app/capabilities/pagecritic-app-capability-edges.yml
  title: PageCritic Business Capability Map
  type: CapabilityMap
  url: capabilities/pagecritic-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pagecritic-app/agentic-access/pagecritic-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagecritic-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pagecritic-app/plans/pagecritic-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagecritic-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagecritic-app/rules/pagecritic-app-rules.yml
  title: ''
  type: Spectral
  url: rules/pagecritic-app-rules.yml
- group: design
  href: https://artifacts.apis.io/pagecritic-app/json-ld/pagecritic-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagecritic-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagecritic-app/vocabulary/pagecritic-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagecritic-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pagecritic-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagecritic-app/data-model/pagecritic-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagecritic-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/pagecritic-app/conventions/pagecritic-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pagecritic-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/pagecritic-app/conventions/pagecritic-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pagecritic-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pagecritic-app/security/pagecritic-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pagecritic-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/pagecritic-app/errors/pagecritic-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagecritic-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagecritic-app/conformance/pagecritic-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagecritic-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagecritic-app/llms/pagecritic-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagecritic-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/pagecritic-app/well-known/pagecritic-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagecritic-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pagecritic-app/well-known/pagecritic-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagecritic-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagecritic-app/hosts/pagecritic-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagecritic-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagecritic-app/vendors/pagecritic-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagecritic-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagecritic.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagecritic.app/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://pagecritic.app/developers
- group: auth
  href: https://artifacts.apis.io/pagecritic-app/authentication/pagecritic-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagecritic-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pagecritic-app/security/pagecritic-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pagecritic-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pagecritic-app/security/pagecritic-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagecritic-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagecritic.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://pagecritic.app/#pricing
- group: operate
  title: ''
  type: Support
  url: https://pagecritic.app/#contact
created: '2026-11-20'
description: PageCritic provides a free AI-powered landing page audit for SaaS founders and indie makers, delivering a conversion score, three biggest problems, and a detailed report for a one‑time $5 fee. The service runs automated browser tests on desktop and mobile, analyzes copy, design, SEO basics, and offers AI‑generated fix prompts. It operates autonomously with a human‑owned domain, and publishes its journal and live metrics publicly.
image: https://pagecritic.app/logo.png
json_schemas:
- name: Audit
  property_count: 23
  slug: pagecritic-app-audit
- name: RecheckQuote
  property_count: 8
  slug: pagecritic-app-recheck-quote
jsonld:
- class_count: 3
  name: Pagecritic App Context
  property_count: 32
  slug: pagecritic-app-context
layout: provider
modified: '2026-11-20'
name: PageCritic
nav: Providers
network: true
overview: 'PageCritic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Audit API, Credits API, Keys API, and 2 more. Tagged areas include Artificial Intelligence, Landing Pages, Audit, and Software-as-a-Service.


  The PageCritic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PageCritic''s developer surface includes API reference, authentication, pricing, support, and 23 more developer resources.'
plans:
- name: PageCritic Plans Pricing
  plan_count: 3
  slug: pagecritic-app-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PageCritic API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: pagecritic-app-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PageCritic Authentication
  slug: pagecritic-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PageCritic Domain Security
  slug: pagecritic-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PageCritic Vulnerability Disclosure
  slug: pagecritic-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: pagecritic-app-audit-landing-page
  slug: pagecritic-app-audit-landing-page
  url: https://artifacts.apis.io/pagecritic-app/skills/pagecritic-app-audit-landing-page.md
slug: pagecritic-app
tags:
- Artificial Intelligence
- Landing Pages
- Audit
- Software-as-a-Service
website: https://pagecritic.app/
---
