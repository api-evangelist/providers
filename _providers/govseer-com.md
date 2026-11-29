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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 1
  name: Govseer Agentic Access
  operation_count: 2
  slug: govseer-com-agentic-access
  summary_line: 2 operations · 2 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://govseer-api-823928849037.europe-west1.run.app
  baseurl_source: declared
  description: Read a safety data sheet and get the label in the shop's languages.
  name: Govseer Labels API
  slug: govseer-com-labels-api
- baseURL: https://govseer-api-823928849037.europe-west1.run.app
  baseurl_source: declared
  description: The hazard fields marketplaces ask sellers for.
  name: Govseer Marketplaces API
  slug: govseer-com-marketplaces-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/govseer-com/data-model/govseer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govseer-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/govseer-com/agentic-access/govseer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/govseer-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/govseer-com/plans/govseer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govseer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/rules/govseer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/govseer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/vocabulary/govseer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govseer-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/govseer-com/changelog/govseer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/govseer-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/errors/govseer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/govseer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/govseer-com/conformance/govseer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govseer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/govseer-com/llms/govseer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govseer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/govseer-com/hosts/govseer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govseer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/govseer-com/vendors/govseer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govseer-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/govseer-com/security/govseer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govseer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govseer.com
- group: docs
  title: ''
  type: Documentation
  url: https://govseer.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://govseer.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://govseer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://govseer.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://govseer.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/govseer
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/60384557-d9810df3-d115-4403-bb9b-fcbe9b810eec?action=collection%2Ffork&source=rip_html
created: '2026-11-24'
description: Govseer provides a SaaS platform for product and packaging compliance, offering tools to generate EU CLP hazard labels, US EPR tracking, safety data sheet gap checks, Quebec French label verification, and Amazon hazardous goods listing reviews. The service helps manufacturers ensure regulatory compliance across multiple jurisdictions, delivering automated checks, reporting, and guidance through an API and web interface.
layout: provider
modified: '2026-11-24'
name: Govseer
nav: Providers
network: true
overview: 'Govseer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Labels API and Marketplaces API. Tagged areas include Company, Compliance, Packaging, and Hazard Labels.


  The Govseer catalog on APIs.io includes 1 Spectral governance ruleset.


  Govseer''s developer surface includes changelog, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Govseer Plans Pricing
  plan_count: 15
  slug: govseer-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Govseer API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: govseer-com-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 12.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 19.0
    discoverability: 51.8
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Govseer Domain Security
  slug: govseer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: govseer-com
tags:
- Company
- Compliance
- Packaging
- Hazard Labels
website: https://govseer.com
---
