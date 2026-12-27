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
    agent_card: near-conformant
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
  score: 23.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for UKRFISH public association providing analytics and data.
  name: UKRFISH API
  slug: ukrfish-api
- description: 'ukrfish-ai Api API: 28 operations.'
  name: ukrfish-ai Api API
  slug: ukrfish-ai-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/ukrfish-org/rules/ukrfish-org-rules.yml
  title: ''
  type: Spectral
  url: rules/ukrfish-org-rules.yml
- group: design
  href: https://artifacts.apis.io/ukrfish-org/json-ld/ukrfish-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ukrfish-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/ukrfish-org/vocabulary/ukrfish-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ukrfish-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ukrfish-org/data-model/ukrfish-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ukrfish-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/ukrfish-org/errors/ukrfish-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ukrfish-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ukrfish-org/conformance/ukrfish-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ukrfish-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ukrfish-org/llms/ukrfish-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ukrfish-org-llms.txt
- group: other
  href: https://artifacts.apis.io/ukrfish-org/a2a/ukrfish-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ukrfish-org-a2a.yml
- group: other
  href: https://artifacts.apis.io/ukrfish-org/hosts/ukrfish-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ukrfish-org-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ukrfish.org/news
- group: start
  title: ''
  type: Login
  url: https://app.ukrfish.org/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ukrfish.org/
- group: auth
  href: https://artifacts.apis.io/ukrfish-org/security/ukrfish-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukrfish-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ukrfish.org/
created: '2026-11-27'
description: UKRFISH is a public association of the fishing industry in Ukraine, providing analytics, a water bodies map, a fish directory, and digital membership tools. It offers market analysis, regulatory support, and a community platform for professionals, aiming to influence sector development and provide data-driven resources.
image: https://ukrfish.org/logo.png
json_schemas:
- name: AlignmentIn
  property_count: 2
  slug: ukrfish-org-alignment-in
- name: CommentIn
  property_count: 2
  slug: ukrfish-org-comment-in
- name: ProposalIn
  property_count: 8
  slug: ukrfish-org-proposal-in
- name: TargetIn
  property_count: 2
  slug: ukrfish-org-target-in
- name: TransitionIn
  property_count: 2
  slug: ukrfish-org-transition-in
- name: VersionIn
  property_count: 2
  slug: ukrfish-org-version-in
jsonld:
- class_count: 9
  name: Ukrfish Org Context
  property_count: 26
  slug: ukrfish-org-context
layout: provider
modified: '2026-11-27'
name: UKRFISH
nav: Providers
network: true
overview: 'UKRFISH publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including ukrfish-ai Api API, and 1 more. Tagged areas include Company, Fishing, Analytics, Community, and Ukraine.


  The UKRFISH catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UKRFISH''s developer surface includes documentation and 13 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: UKRFISH API Rules
  rule_count: 35
  severity_counts:
    error: 30
    hint: 0
    info: 3
    warn: 2
  slug: ukrfish-org-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: UKRFISH Domain Security
  slug: ukrfish-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ukrfish-org
tags:
- Company
- Fishing
- Analytics
- Community
- Ukraine
- Water Resources
website: https://ukrfish.org/
---
