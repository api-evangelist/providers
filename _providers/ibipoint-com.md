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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ibiPoint Agentic Access
  operation_count: 1
  slug: ibipoint-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://ibipoint.com/esimshop/wp-json/ibipoint
  baseurl_source: spec
  description: Prepaid travel eSIM data plans for 200+ countries.
  name: eSIM Catalog
  slug: esim-catalog
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/ibipoint-com/agentic-access/ibipoint-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ibipoint-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ibipoint-com/rules/ibipoint-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ibipoint-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ibipoint-com/json-ld/ibipoint-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ibipoint-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ibipoint-com/vocabulary/ibipoint-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ibipoint-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ibipoint-com/data-model/ibipoint-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ibipoint-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://ibipoint.com/esimshop/en-gb/privacy-policy/
- group: design
  href: https://artifacts.apis.io/ibipoint-com/errors/ibipoint-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ibipoint-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ibipoint-com/conformance/ibipoint-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ibipoint-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ibipoint-com/llms/ibipoint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ibipoint-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ibipoint-com/well-known/ibipoint-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ibipoint-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ibipoint-com/well-known/ibipoint-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ibipoint-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ibipoint-com/hosts/ibipoint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ibipoint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ibipoint-com/vendors/ibipoint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ibipoint-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ibipoint.com/esimshop/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.ibipoint.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ibipoint.com/esimshop/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://blog.ibipoint.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ibiPoint
- group: auth
  href: https://artifacts.apis.io/ibipoint-com/security/ibipoint-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ibipoint-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ibipoint-com/security/ibipoint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ibipoint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ibipoint.com/
created: '2026-11-11'
description: ibiPoint provides prepaid travel eSIMs covering over 200 destinations worldwide. Customers can instantly purchase data plans with no contracts, no apps, and no account required. The service delivers premium 4G/5G connectivity, allowing travelers to stay online across countries with a simple eSIM activation. ibiPoint focuses on fast, reliable mobile data for global travelers, emphasizing convenience and flexibility.
image: https://ibipoint.com/esimshop/wp-content/uploads/2026/01/OG_1200x630.png
json_schemas:
- name: JsonRpcError
  property_count: 3
  slug: ibipoint-com-json-rpc-error
- name: JsonRpcRequest
  property_count: 4
  slug: ibipoint-com-json-rpc-request
- name: JsonRpcSuccess
  property_count: 3
  slug: ibipoint-com-json-rpc-success
jsonld:
- class_count: 7
  name: Ibipoint Com Context
  property_count: 21
  slug: ibipoint-com-context
layout: provider
modified: '2026-11-11'
name: ibiPoint
nav: Providers
network: true
overview: 'ibiPoint is listed with 1 API on the [APIs.io](https://apis.io/) network: eSIM Catalog. Tagged areas include Company, Travel, eSIM, Mobile Data, and Global.


  The ibiPoint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ibiPoint''s developer surface includes support, engineering blog, and 19 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ibiPoint API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: ibipoint-com-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 29.6
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ibipoint-com/ibipoint-com-2026-12-08T215745.png
security:
- kind: domain-security
  name: ibiPoint Domain Security
  slug: ibipoint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ibiPoint Vulnerability Disclosure
  slug: ibipoint-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ibipoint-com
tags:
- Company
- Travel
- eSIM
- Mobile Data
- Global
website: https://ibipoint.com/
---
