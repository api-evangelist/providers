---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.openei.org
  baseurl_source: declared
  description: 'The U.S. Utility Rate Database (URDB) API returns utility rate structures collected and updated by Illinois State University on behalf of the U.S. Department of Energy and housed on OpenEI.org. Rates '
  name: OpenEI Utility Rates API
  slug: utility-rates
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/openei/capabilities/openei-capability-edges.yml
  title: OpenEI Business Capability Map
  type: CapabilityMap
  url: capabilities/openei-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openei/plans/openei-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openei-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openei/rules/openei-rules.yml
  title: ''
  type: Spectral
  url: rules/openei-rules.yml
- group: design
  href: https://artifacts.apis.io/openei/json-ld/openei-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openei-context.jsonld
- group: design
  href: https://artifacts.apis.io/openei/vocabulary/openei-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openei-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openei/data-model/openei-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openei-data-model.yml
- group: design
  href: https://artifacts.apis.io/openei/errors/openei-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/openei-error-codes.yml
- group: design
  href: https://artifacts.apis.io/openei/conformance/openei-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openei-conformance.yml
- group: build
  href: https://artifacts.apis.io/openei/integrations/openei-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openei-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://openei.org/services/
- group: auth
  title: ''
  type: Security
  url: http://www.energy.gov/vulnerability-disclosure-policy
- group: other
  href: https://artifacts.apis.io/openei/hosts/openei-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openei-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://auth.openei.org/register?redir=https://openei.org/wiki/Main+Page
- group: auth
  href: https://artifacts.apis.io/openei/security/openei-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openei-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openei/security/openei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openei-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openei.org/
created: '2026-09-23'
description: OpenEI (Open Energy Information) is a collaborative platform that provides free, open access to energy data, models, and analysis tools. It aims to accelerate the transition to sustainable energy by sharing information, fostering community contributions, and supporting research and policy development. The site hosts a wiki, datasets, and APIs for developers to retrieve energy-related information.
json_schemas:
- name: GetUtilityRatesResponse
  property_count: 57
  slug: openei-get-utility-rates-response
jsonld:
- class_count: 1
  name: Openei Context
  property_count: 57
  slug: openei-context
layout: provider
modified: '2026-12-03'
name: OpenEI
nav: Providers
network: true
overview: 'OpenEI is listed with 1 API on the [APIs.io](https://apis.io/) network: Utility Rates API. Tagged areas include Energy, Data, Open Source, Community, and Research.


  The OpenEI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenEI''s developer surface includes documentation, signup flow, and 14 more developer resources.'
plans:
- name: OpenEI Plans Pricing
  plan_count: 1
  slug: openei-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: OpenEI API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: openei-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 13.2
      score: 16.1
      weight: 0.15
    base: 23.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.82
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.2
    catalog_earned_first_party: 8.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 22.3
    contract_governance: 22.0
    contract_quality: 24.0
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 23.8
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openei/openei-2026-10-11T112054.png
security:
- kind: domain-security
  name: OpenEI Domain Security
  slug: openei-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenEI Vulnerability Disclosure
  slug: openei-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openei
tags:
- Energy
- Data
- Open Source
- Community
- Research
website: https://openei.org/
---
