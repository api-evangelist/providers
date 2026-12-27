---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sveriges Kommuner och Regioner Agentic Access
  operation_count: 18
  slug: skr-se-agentic-access
  summary_line: 18 operations
api_count: 19
apis:
- description: EntryStore REST/search interface for SKR's DCAT-AP catalog of 26 datasets and 93 distributions (CSV, XLSX, JSON); supports Solr search and RDF/XML catalog export, harvested into Sveriges dataportal.
  name: SKR Open Data Catalog (EntryStore DCAT)
  slug: open-data-catalog
- baseURL: https://catalog.skl.se/rowstore/
  baseurl_source: declared
  conformant_ops: 0
  description: The Dataset API from Sveriges Kommuner och Regioner — 18 operation(s) for dataset.
  name: Sveriges Kommuner och Regioner Dataset API
  slug: skr-se-dataset-api
- baseURL: https://catalog.skl.se/rowstore/
  baseurl_source: declared
  conformant_ops: 0
  description: SKR open tabular datasets served by RowStore
  name: Sveriges Kommuner och Regioner Datasets API
  slug: skr-se-datasets-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/skr-se/capabilities/skr-se-capability-edges.yml
  title: Sveriges Kommuner och Regioner Business Capability Map
  type: CapabilityMap
  url: capabilities/skr-se-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skr-se/agentic-access/skr-se-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skr-se-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/skr-se/plans/skr-se-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skr-se-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skr-se/rules/skr-se-rules.yml
  title: ''
  type: Spectral
  url: rules/skr-se-rules.yml
- group: design
  href: https://artifacts.apis.io/skr-se/vocabulary/skr-se-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skr-se-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/skr-se/conventions/skr-se-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skr-se-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skr-se/security/skr-se-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/skr-se-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/skr-se/errors/skr-se-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skr-se-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skr-se/conformance/skr-se-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skr-se-conformance.yml
- group: auth
  href: https://artifacts.apis.io/skr-se/well-known/skr-se-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skr-se-security.txt
- group: auth
  href: https://artifacts.apis.io/skr-se/well-known/skr-se-extra-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skr-se-extra-security.txt
- group: auth
  href: https://artifacts.apis.io/skr-se/well-known/skr-se-catalog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skr-se-catalog-security.txt
- group: agent
  href: https://artifacts.apis.io/skr-se/well-known/skr-se-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skr-se-well-known.yml
- group: other
  href: https://artifacts.apis.io/skr-se/hosts/skr-se-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skr-se-hosts.yml
- group: build
  href: https://artifacts.apis.io/skr-se/integrations/skr-se-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skr-se-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/skr-se/security/skr-se-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skr-se-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skr-se/security/skr-se-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skr-se-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skr.se
- group: operate
  title: ''
  type: Support
  url: https://skr.se/omskr/kontaktaskr.8317.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skr.se/omskr/personuppgifterochdataskyddinomskr.8213.html
- group: company
  title: ''
  type: Blog
  url: https://skr.se/pressrum.1431.html
- group: docs
  title: ''
  type: Documentation
  url: https://skr.se/resurserochhjalpmedel/skrsoppnadata.8439.html
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://skr.se/omwebbplatsen/tillganglighetsredogorelse.256.html
created: '2026-11-10'
description: Sveriges Kommuner och Regioner (SKR, formerly SKL; Swedish Association of Local Authorities and Regions) is the employers' and member organisation for all of Sweden's 290 municipalities and 21 regions. It publishes open data about municipalities and regions under the PSI directive and Sweden's 2022 open data act through an EntryScape DCAT catalog at catalog.skl.se, harvested by Sveriges dataportal, with tabular datasets served as auto-generated RowStore JSON query APIs.
image: https://skr.se/images/18.173bd41519990fe0bc85d5d5/1759219869718/Open-graph.webp
layout: provider
modified: '2026-11-10'
name: Sveriges Kommuner och Regioner
nav: Providers
network: true
overview: 'Sveriges Kommuner och Regioner publishes 19 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Dataset API, Datasets API, and 1 more. Tagged areas include Company, Government, Local Government, Open Data, and Sweden.


  The Sveriges Kommuner och Regioner catalog on APIs.io includes 1 Spectral governance ruleset.


  Sveriges Kommuner och Regioner''s developer surface includes support, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Sveriges Kommuner och Regioner Plans Pricing
  plan_count: 1
  slug: skr-se-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Sveriges Kommuner och Regioner Rate Limits
  slug: skr-se-rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Sveriges Kommuner och Regioner API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: skr-se-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 13.3
      score: 24.5
      weight: 0.15
    base: 30.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 41.3
    developer_ergonomics: 16.3
    discoverability: 82.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.4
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Sveriges Kommuner och Regioner Domain Security
  slug: skr-se-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sveriges Kommuner och Regioner Vulnerability Disclosure
  slug: skr-se-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: skr-se
tags:
- Company
- Government
- Local Government
- Open Data
- Sweden
- Public Sector
- Statistics
- Healthcare
website: https://skr.se
---
