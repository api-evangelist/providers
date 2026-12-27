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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public court case data API providing case details, cause lists, court structure and legal checks.
  name: eCourtsIndia
  slug: ecourtsindia
- baseURL: https://mcp.ecourtsindia.com
  baseurl_source: declared
  description: Billion Insights Ventures API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-06); not the provider's own document.
  name: Billion Insights Ventures API
  slug: billioninsightsventures-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/billioninsightsventures-com/rules/billioninsightsventures-com-rules.yml
  title: ''
  type: Spectral
  url: rules/billioninsightsventures-com-rules.yml
- group: design
  href: https://artifacts.apis.io/billioninsightsventures-com/json-ld/billioninsightsventures-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/billioninsightsventures-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/billioninsightsventures-com/vocabulary/billioninsightsventures-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/billioninsightsventures-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/billioninsightsventures-com/data-model/billioninsightsventures-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/billioninsightsventures-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/billioninsightsventures-com/conformance/billioninsightsventures-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billioninsightsventures-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/billioninsightsventures-com/llms/billioninsightsventures-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/billioninsightsventures-com-llms.txt
- group: other
  href: https://artifacts.apis.io/billioninsightsventures-com/a2a/billioninsightsventures-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/billioninsightsventures-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/billioninsightsventures-com/well-known/billioninsightsventures-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/billioninsightsventures-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/billioninsightsventures-com/hosts/billioninsightsventures-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/billioninsightsventures-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/billioninsightsventures-com/vendors/billioninsightsventures-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/billioninsightsventures-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://billioninsightsventures.com/apis/registered-deeds-api/
- group: auth
  href: https://artifacts.apis.io/billioninsightsventures-com/security/billioninsightsventures-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billioninsightsventures-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://billioninsightsventures.com
- group: docs
  title: ''
  type: APIReference
  url: https://billioninsightsventures.com/apis/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://billioninsightsventures.com/apis/
- group: company
  title: ''
  type: Blog
  url: https://billioninsightsventures.com/blog/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://billioninsightsventures.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Billion Insights Ventures Private Limited, based in Noida, India, provides public‑records infrastructure through its eCourtsIndia, IndiaCos and India Property Register platforms. It offers APIs that give developers access to court case data, company and LLP information, and land‑record details, enabling applications that require legal, commercial or property insights across the Indian jurisdiction.
image: https://billioninsightsventures.com/og.png
json_schemas:
- name: GetApiV1CitiesResponse
  property_count: 2
  slug: billioninsightsventures-com-get-api-v1-cities-response
jsonld:
- class_count: 1
  name: Billioninsightsventures Com Context
  property_count: 2
  slug: billioninsightsventures-com-context
layout: provider
modified: '2026-12-06'
name: Billion Insights Ventures
nav: Providers
network: true
overview: 'Billion Insights Ventures is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Records, India, and Data.


  The Billion Insights Ventures catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Billion Insights Ventures'' developer surface includes signup flow, API reference, engineering blog, and 13 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Billion Insights Ventures API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: billioninsightsventures-com-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 21.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.32
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 20.8
    developer_ergonomics: 18.6
    discoverability: 82.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Billion Insights Ventures Domain Security
  slug: billioninsightsventures-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: billioninsightsventures-com
tags:
- Company
- Public Records
- India
- Data
website: https://billioninsightsventures.com
---
