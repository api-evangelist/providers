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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.tapresearch.com
  baseurl_source: declared
  description: TapResearch API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: TapResearch API
  slug: tapresearch-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/tapresearch/vendors/tapresearch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tapresearch-vendors.yml
- group: design
  href: https://artifacts.apis.io/tapresearch/rules/tapresearch-rules.yml
  title: ''
  type: Spectral
  url: rules/tapresearch-rules.yml
- group: design
  href: https://artifacts.apis.io/tapresearch/json-ld/tapresearch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tapresearch-context.jsonld
- group: design
  href: https://artifacts.apis.io/tapresearch/vocabulary/tapresearch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tapresearch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tapresearch/data-model/tapresearch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tapresearch-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tapresearch/changelog/tapresearch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tapresearch-changelog.yml
- group: design
  href: https://artifacts.apis.io/tapresearch/conformance/tapresearch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tapresearch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tapresearch/llms/tapresearch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapresearch-llms.txt
- group: auth
  href: https://artifacts.apis.io/tapresearch/well-known/tapresearch-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tapresearch-help-security.txt
- group: agent
  href: https://artifacts.apis.io/tapresearch/well-known/tapresearch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tapresearch-well-known.yml
- group: other
  href: https://artifacts.apis.io/tapresearch/hosts/tapresearch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tapresearch-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tapresearch.com/master/tos
- group: operate
  title: ''
  type: Support
  url: https://help.tapresearch.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://tapresearch.com/create-account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tapresearch.com/legal/privacy-policy-en
- group: company
  title: ''
  type: Newsroom
  url: https://www.tapresearch.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://tapresearch.com/get-started/
- group: company
  title: ''
  type: Blog
  url: https://tapresearch.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tapresearch.com/
- group: auth
  href: https://artifacts.apis.io/tapresearch/security/tapresearch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapresearch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tapresearch.com
coverage:
  checked: '2026-12-18'
  detail: The developer portal is a JavaScript‑rendered site with no publicly accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 404
    url: https://api.tapresearch.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: TapResearch provides a platform that connects app developers and publishers with consumer research opportunities, offering rewards for survey participation. The company emphasizes a design focused on rewarding users, as highlighted by its tagline ‘More rewarding by design’. Their site includes resources for publishers and researchers, case studies, a blog, and a trust center, reflecting a comprehensive approach to market research and user engagement.
image: https://cdn.tapresearch.com/assets/marketing/site-preview-207d9e6df908a7c59d22e1cad29096d2fdf758d2e5717fba90853be93a244d0e.png
json_schemas:
- name: PostApiV1CustomQualificationsRequest
  property_count: 1
  slug: tapresearch-post-api-v1-custom-qualifications-request
jsonld:
- class_count: 1
  name: Tapresearch Context
  property_count: 1
  slug: tapresearch-context
layout: provider
modified: '2026-12-17'
name: TapResearch
nav: Providers
network: true
overview: 'TapResearch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Market Research, Rewards, Mobile App, Publishers, and Researchers.


  The TapResearch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TapResearch''s developer surface includes changelog, support, signup flow, getting-started guide, engineering blog, documentation, and 15 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: TapResearch API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: tapresearch-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 27.9
    discoverability: 85.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TapResearch Domain Security
  slug: tapresearch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tapresearch
tags:
- Market Research
- Rewards
- Mobile App
- Publishers
- Researchers
website: https://tapresearch.com
---
