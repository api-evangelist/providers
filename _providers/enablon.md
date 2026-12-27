---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: bearer
    cli: false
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
  score: 16.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Enablon API documentation is behind a login page, requiring authentication.
  name: Enablon API
  slug: enablon-api-2
- baseURL: https://oneidleo.wolterskluwer.eu
  baseurl_source: declared
  description: 'Enablon API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Enablon API
  slug: enablon-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/enablon/rules/enablon-rules.yml
  title: ''
  type: Spectral
  url: rules/enablon-rules.yml
- group: design
  href: https://artifacts.apis.io/enablon/json-ld/enablon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enablon-context.jsonld
- group: design
  href: https://artifacts.apis.io/enablon/vocabulary/enablon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enablon-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/enablon/data-model/enablon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enablon-data-model.yml
- group: design
  href: https://artifacts.apis.io/enablon/conformance/enablon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enablon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enablon/llms/enablon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enablon-llms.txt
- group: other
  href: https://artifacts.apis.io/enablon/hosts/enablon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enablon-hosts.yml
- group: other
  href: https://artifacts.apis.io/enablon/vendors/enablon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enablon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wolterskluwer.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wolterskluwer.com/en/privacy-cookies
- group: company
  title: ''
  type: Newsroom
  url: https://www.wolterskluwer.com/en/news
- group: other
  title: ''
  type: Leadership
  url: https://www.wolterskluwer.com/en/about-us/management
- group: docs
  title: ''
  type: Documentation
  url: https://docs.enablon.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Enablon
- group: auth
  href: https://artifacts.apis.io/enablon/security/enablon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enablon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enablon.com
- group: company
  title: ''
  type: Blog
  url: https://www.wolterskluwer.com/en/solutions/enablon/blog
coverage:
  checked: '2026-11-07'
  detail: Enablon API documentation requires login, returning a login page.
  evidence:
  - status: 200
    url: https://docs.enablon.com/login.action?os_destination=%2Findex.action&permissionViolation=true
  reason: auth-required
  state: gated
created: '2026-11-06'
description: Enablon, part of Wolters Kluwer, delivers an integrated risk‑management platform that helps enterprises manage environmental, health & safety (EHS), operational risk, sustainability, and compliance. Leveraging innovative technology, the solution enables organizations to create safer, more responsible, and sustainable operations across global value chains, offering features such as process safety management, control of work, ESG reporting, and AI‑driven insights to boost productivity and resilience.
image: https://assets.contenthub.wolterskluwer.com/api/public/content/9d6896e5416442ce947e8df20670658e?v=79a0c325
json_schemas:
- name: PostAuthTokenRequest
  property_count: 4
  slug: enablon-post-auth-token-request
- name: PostAuthTokenResponse
  property_count: 1
  slug: enablon-post-auth-token-response
jsonld:
- class_count: 2
  name: Enablon Context
  property_count: 5
  slug: enablon-context
layout: provider
modified: '2026-11-06'
name: Enablon
nav: Providers
network: true
overview: 'Enablon is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include EHS, Risk Management, Sustainability, Compliance, and Enterprise Software.


  The Enablon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Enablon''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Enablon Plans Pricing
  plan_count: 0
  slug: enablon-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Enablon API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: enablon-rules
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.71
  coverage:
    artifact_dirs: 29
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Enablon Authentication
  slug: enablon-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Enablon Domain Security
  slug: enablon-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: enablon
tags:
- EHS
- Risk Management
- Sustainability
- Compliance
- Enterprise Software
website: https://www.enablon.com
---
