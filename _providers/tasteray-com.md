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
    agentic_access: derived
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
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TasteRay Agentic Access
  operation_count: 2
  slug: tasteray-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.tasteray.com
  baseurl_source: declared
  description: The Explain API from TasteRay, for explain.
  name: TasteRay Explain API
  slug: tasteray-com-explain-api
- baseURL: https://api.tasteray.com
  baseurl_source: declared
  description: The Recommend API from TasteRay, for recommend.
  name: TasteRay Recommend API
  slug: tasteray-com-recommend-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/tasteray-com/capabilities/tasteray-com-capability-edges.yml
  title: TasteRay Business Capability Map
  type: CapabilityMap
  url: capabilities/tasteray-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/tasteray-com/vocabulary/tasteray-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tasteray-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tasteray-com/data-model/tasteray-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tasteray-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tasteray-com/agentic-access/tasteray-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tasteray-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tasteray-com/rules/tasteray-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tasteray-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tasteray-com/errors/tasteray-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tasteray-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tasteray-com/conformance/tasteray-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tasteray-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tasteray-com/llms/tasteray-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tasteray-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tasteray-com/well-known/tasteray-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tasteray-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tasteray-com/well-known/tasteray-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tasteray-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tasteray-com/hosts/tasteray-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tasteray-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tasteray-com/vendors/tasteray-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tasteray-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tasteray.com/business/security
- group: start
  title: ''
  type: Sandbox
  url: https://api.tasteray.com/playground
- group: other
  title: ''
  type: Leadership
  url: https://www.tasteray.com/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tasteray.com\
- group: auth
  href: https://artifacts.apis.io/tasteray-com/security/tasteray-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tasteray-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tasteray-com/security/tasteray-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tasteray-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tasteray.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.tasteray.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.tasteray.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.tasteray.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tasteray
created: '2026-12-02'
description: TasteRay provides an emotional‑AI recommendation API that suggests movies, TV series, books, games and more, explaining each pick with a natural‑language reason. Users can obtain up to three personalized recommendations per session, with options to expand for additional choices. The service offers a free playground without signup, and paid plans for higher usage. It targets entertainment enthusiasts and developers seeking AI‑driven content curation.
image: https://www.tasteray.com/og-image.png
json_schemas:
- name: ExplanationRequest
  property_count: 0
  slug: tasteray-com-explanation-request
- name: ExplanationResponse
  property_count: 0
  slug: tasteray-com-explanation-response
- name: RecommendationRequest
  property_count: 0
  slug: tasteray-com-recommendation-request
- name: RecommendationResponse
  property_count: 0
  slug: tasteray-com-recommendation-response
layout: provider
modified: '2026-12-02'
name: TasteRay
nav: Providers
network: true
overview: 'TasteRay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Explain API and Recommend API. Tagged areas include Company, Artificial Intelligence, Recommendations, and Entertainment.


  The TasteRay catalog on APIs.io includes 1 Spectral governance ruleset.


  TasteRay''s developer surface includes sandbox, documentation, and 21 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: TasteRay API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: tasteray-com-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 56.7
    developer_ergonomics: 20.9
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TasteRay Domain Security
  slug: tasteray-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: TasteRay Vulnerability Disclosure
  slug: tasteray-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tasteray-com
tags:
- Company
- Artificial Intelligence
- Recommendations
- Entertainment
website: https://www.tasteray.com/
---
