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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Unpaywall Agentic Access
  operation_count: 2
  slug: unpaywall-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.unpaywall.org/v2
  baseurl_source: declared
  description: Look up open access status by DOI
  name: Unpaywall DOI Lookup API
  slug: unpaywall-doi-lookup-api
- baseURL: https://api.unpaywall.org/v2
  baseurl_source: declared
  description: Search articles by title
  name: Unpaywall Search API
  slug: unpaywall-search-api
artifact_total: 17
collections:
- collection_type: open
  name: Unpaywall DOI Lookup API
  slug: open-unpaywall-doi-lookup-api
- collection_type: open
  name: Unpaywall DOI Lookup Search API
  slug: open-unpaywall-search-api
- collection_type: open
  name: Unpaywall API
  slug: open-unpaywall
common:
- group: commercial
  href: https://artifacts.apis.io/unpaywall/plans/unpaywall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unpaywall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unpaywall/rate-limits/unpaywall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unpaywall-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unpaywall/finops/unpaywall-finops.yml
  title: ''
  type: FinOps
  url: finops/unpaywall-finops.yml
- group: other
  href: https://artifacts.apis.io/unpaywall/capabilities/unpaywall-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/unpaywall-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unpaywall/agentic-access/unpaywall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unpaywall-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unpaywall/security/unpaywall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unpaywall-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ourresearch
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/impactstory
- group: company
  title: ''
  type: Website
  url: https://unpaywall.org
- group: docs
  title: ''
  type: Documentation
  url: https://unpaywall.org/products/api
- group: other
  title: ''
  type: DataFormat
  url: https://unpaywall.org/data-format
- group: operate
  title: ''
  type: Support
  url: https://support.unpaywall.org
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/unpaywall/refs/heads/main/vocabulary/unpaywall-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/unpaywall/refs/heads/main/json-ld/unpaywall-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://unpaywall.org/llms.txt
created: '2025-02-06'
description: The Unpaywall REST API gives anyone free, programmatic access to the Unpaywall database of open access scholarly articles. The database covers over 120 million articles with Crossref DOIs and provides free, legal full-text links where available, with metadata on OA status (gold, hybrid, bronze, green), host type (publisher, repository), version (published, accepted, submitted), and license information.
examples:
- key_count: 2
  name: Unpaywall Get Doi Example
  slug: unpaywall-get-doi-example
- key_count: 2
  name: Unpaywall Search Example
  slug: unpaywall-search-example
finops:
- has_sources: false
  method: generated
  name: Unpaywall Finops
  primary_unit: request
  service_category: API
  slug: unpaywall-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unpaywall.png
json_schemas:
- name: Unpaywall Article Object
  property_count: 23
  slug: unpaywall-article
json_structures:
- name: Unpaywall Article Structure
  property_count: 0
  slug: unpaywall-article-structure
jsonld:
- class_count: 8
  name: Unpaywall Context
  property_count: 37
  slug: unpaywall-context
layout: provider
modified: '2026-05-19'
name: Unpaywall
nav: Providers
network: true
overview: 'Unpaywall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: DOI Lookup API and Search API. Tagged areas include Open Access, Scholarly Articles, Research, Academic, and Library.


  The Unpaywall catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Unpaywall''s developer surface includes documentation, support, and 13 more developer resources.'
plans:
- name: Unpaywall Plans Pricing
  plan_count: 3
  slug: unpaywall-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Unpaywall Rate Limits
  slug: unpaywall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unpaywall — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: unpaywall-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Unpaywall API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: unpaywall-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 18.4
      score: 4.9
      weight: 0.15
    base: 27.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.95
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.9
    catalog_earned_first_party: 0.0
    catalog_gap: 51.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.6
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 64.8
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/unpaywall/unpaywall-2026-06-20T200345.png
security:
- kind: domain-security
  name: Unpaywall Domain Security
  slug: unpaywall-domain-security
  summary_line: TLSv1.3
slug: unpaywall
tags:
- Open Access
- Scholarly Articles
- Research
- Academic
- Library
- DOI
- Science
website: https://unpaywall.org
---
