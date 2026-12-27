---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Springer Nature Agentic Access
  operation_count: 4
  slug: springer-nature-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- description: The legacy Metadata API provides metadata retrieval for Springer publications. Returns article and book metadata via DOI, journal name, ISSN, or keyword. Predecessor to the Meta API with slightly diff
  name: Springer Nature Metadata API
  slug: springer-nature-metadata-api
- description: Premium full-text API providing content retrieval for licensed Springer Nature publications including text and data mining (TDM) capabilities. Requires institutional or premium API access. Returns XML
  name: Springer Nature Full Text API
  slug: springer-nature-fulltext-api
- baseURL: https://api.springernature.com/openaccess
  baseurl_source: contract
  description: The Open Access API from Springer Nature — 2 operation(s) for open access.
  name: Springer Nature Open Access API
  phrasing_intents:
  - id: searchOpenAccess
    intent: Search open access publications
    question: How do I find open access articles on a topic?
  - id: searchOpenAccessJats
    intent: Get open access metadata as JATS XML
    question: Can I get open access article metadata in JATS XML format?
  phrasing_ops: 2
  slug: springer-nature-open-access-api
- baseURL: https://api.springernature.com/meta/v2
  baseurl_source: declared
  description: The Search API from Springer Nature — 2 operation(s) for search.
  name: Springer Nature Search API
  phrasing_intents:
  - id: searchMetadata
    intent: Search Springer Nature publication metadata
    question: Can I search Springer Nature publications by keyword and get abstracts back?
  - id: searchMetadataPam
    intent: Search metadata in PAM format
    question: Is there a PAM-formatted output for publication metadata?
  phrasing_ops: 2
  slug: springer-nature-search-api
artifact_total: 21
collections:
- collection_type: open
  name: Springer Nature Meta API
  slug: open-springer-nature-meta
- collection_type: open
  name: Springer Nature Meta Open Access API
  slug: open-springer-nature-open-access-api
- collection_type: open
  name: Springer Nature Open Access API
  slug: open-springer-nature-openaccess
- collection_type: open
  name: Springer Nature Meta Open Access Search API
  slug: open-springer-nature-search-api
common:
- group: commercial
  href: https://artifacts.apis.io/springer-nature/plans/springer-nature-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/springer-nature-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/springer-nature/finops/springer-nature-finops.yml
  title: ''
  type: FinOps
  url: finops/springer-nature-finops.yml
- group: agent
  href: https://artifacts.apis.io/springer-nature/agentic-access/springer-nature-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/springer-nature-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/springer-nature/security/springer-nature-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/springer-nature-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/springer-nature/authentication/springer-nature-authentication.yml
  title: ''
  type: Authentication
  url: authentication/springer-nature-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/springernature
- group: start
  title: ''
  type: Portal
  url: https://dev.springernature.com/
- group: start
  title: ''
  type: Signup
  url: https://dev.springernature.com/signup
- group: company
  title: ''
  type: Website
  url: https://www.springernature.com/
- group: other
  title: ''
  type: API Playground
  url: https://dev.springernature.com/docs/live-documentation/
- group: operate
  title: ''
  type: RateLimits
  url: https://dev.springernature.com/docs/rate-limit-details/rate-limits/
- group: commercial
  title: ''
  type: Terms and Conditions
  url: https://dev.springernature.com/terms-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/springernature
- group: company
  title: ''
  type: Blog
  url: https://www.springernature.com/gp/researchers/the-source
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/springernature/holmes-mcp-integrations
created: '2025-02-06'
description: Springer Nature is a globally recognized leader in scientific, technical, and medical publishing, providing access to a wide array of scholarly and professional content. Their developer APIs empower developers to integrate high-quality research metadata, open access full-text content, and text mining capabilities into applications, platforms, and research tools. The APIs cover metadata search, full-text retrieval, open access content, and rich scholarly publication data.
examples:
- key_count: 4
  name: Springer Nature Search Publications Example
  slug: springer-nature-search-publications-example
finops:
- has_sources: true
  method: generated
  name: Springer Nature Finops
  primary_unit: ''
  service_category: Content / Publishing
  slug: springer-nature-finops
  template: false
image: https://resource-cms.springernature.com/springer-cms/rest/v1/content/26613678/data/Springer_Nature_Logo_April21.png
json_schemas:
- name: Springer Nature Publication Record
  property_count: 24
  slug: springer-nature-publication
json_structures:
- name: Springer Nature Publication Structure
  property_count: 0
  slug: springer-nature-publication-structure
jsonld:
- class_count: 21
  name: Springer Nature Context
  property_count: 15
  slug: springer-nature-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Springer Nature
nav: Providers
network: true
overview: 'Springer Nature publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Open Access API, Search API, and 2 more. Tagged areas include Scholarly Publishing, Open Access, Research, Scholarly Content, and Publishing.


  The Springer Nature catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Springer Nature''s developer surface includes authentication, developer portal, signup flow, engineering blog, and 11 more developer resources.'
plans:
- name: Springer Nature Plans Pricing
  plan_count: 1
  slug: springer-nature-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Springer Nature Rate Limits
  slug: springer-nature-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Springer Nature — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: springer-nature-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Springer Nature API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 3
  slug: springer-nature-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 37.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.41
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 64.5
    developer_ergonomics: 44.2
    discoverability: 65.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/springer-nature/springer-nature-2026-06-20T194417.png
security:
- kind: authentication
  name: Springer Nature Authentication
  slug: springer-nature-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Springer Nature Domain Security
  slug: springer-nature-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: springer-nature
tags:
- Scholarly Publishing
- Open Access
- Research
- Scholarly Content
- Publishing
website: https://www.springernature.com/
---
