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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: North Korea Hub Agentic Access
  operation_count: 2
  slug: northkoreahub-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://northkoreahub.com
  baseurl_source: declared
  description: Current access status by nationality
  name: North Korea Hub Access API
  slug: northkoreahub-com-access-api
- baseURL: https://northkoreahub.com
  baseurl_source: declared
  description: Rule-change history
  name: North Korea Hub Changes API
  slug: northkoreahub-com-changes-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/northkoreahub-com/agentic-access/northkoreahub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/northkoreahub-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/northkoreahub-com/rules/northkoreahub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/northkoreahub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/northkoreahub-com/json-ld/northkoreahub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/northkoreahub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/northkoreahub-com/vocabulary/northkoreahub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/northkoreahub-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/northkoreahub-com/data-model/northkoreahub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/northkoreahub-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/northkoreahub-com/conformance/northkoreahub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/northkoreahub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/northkoreahub-com/llms/northkoreahub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northkoreahub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/northkoreahub-com/hosts/northkoreahub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/northkoreahub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/northkoreahub-com/vendors/northkoreahub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/northkoreahub-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/northkoreahub-com/security/northkoreahub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northkoreahub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://northkoreahub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://northkoreahub.com/api/v1/access.json
- group: company
  title: ''
  type: Blog
  url: https://northkoreahub.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://northkoreahub.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://northkoreahub.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://northkoreahub.com/privacy/
created: '2026-11-29'
description: North Korea Hub provides a real‑time dashboard tracking tourist visa access to the Democratic People’s Republic of Korea (DPRK) by nationality. It aggregates data from multiple operators and official sources, updating daily to show which passports are currently permitted, suspended, or banned from entering North Korea. The service also offers related business and trade information, and publishes an open JSON API at https://northkoreahub.com/api/v1/access.json for developers to integrate current access status into their applications.
image: https://northkoreahub.com/assets/pyongyang-skyline.jpg
json_schemas:
- name: AccessTable
  property_count: 6
  slug: northkoreahub-com-access-table
- name: ChangeLog
  property_count: 4
  slug: northkoreahub-com-change-log
jsonld:
- class_count: 5
  name: Northkoreahub Com Context
  property_count: 16
  slug: northkoreahub-com-context
layout: provider
modified: '2026-11-29'
name: North Korea Hub
nav: Providers
network: true
overview: 'North Korea Hub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Access API and Changes API. Tagged areas include Company, Travel, Visa, Tourism, and Data.


  The North Korea Hub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  North Korea Hub''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: North Korea Hub API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: northkoreahub-com-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 36.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.43
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 40.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: North Korea Hub Domain Security
  slug: northkoreahub-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: northkoreahub-com
tags:
- Company
- Travel
- Visa
- Tourism
- Data
website: https://northkoreahub.com/
---
