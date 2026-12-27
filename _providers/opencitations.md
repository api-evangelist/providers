---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenCitations Agentic Access
  operation_count: 9
  slug: opencitations-agentic-access
  summary_line: 9 operations
api_count: 2
apis:
- description: SPARQL endpoints for structured queries against the OpenCitations Meta and Index datasets. Provides access to the full Linked Open Data graph for both bibliographic metadata and citation entity data u
  name: OpenCitations SPARQL Endpoint
  slug: opencitations-sparql-endpoint
- baseURL: https://api.opencitations.net/meta/v1
  baseurl_source: contract
  description: Operations for retrieving works by author
  name: OpenCitations Authors API
  slug: opencitations-authors-api
- baseURL: https://api.opencitations.net/index/v2
  baseurl_source: declared
  description: Operations for retrieving citation metadata and counts
  name: OpenCitations Citations API
  slug: opencitations-citations-api
- baseURL: https://api.opencitations.net/meta/v1
  baseurl_source: contract
  description: Operations for retrieving works by editor
  name: OpenCitations Editors API
  slug: opencitations-editors-api
- baseURL: https://api.opencitations.net/meta/v1
  baseurl_source: contract
  description: Operations for retrieving bibliographic metadata
  name: OpenCitations Metadata API
  slug: opencitations-metadata-api
- baseURL: https://api.opencitations.net/index/v2
  baseurl_source: declared
  description: Operations for retrieving outgoing reference data
  name: OpenCitations References API
  slug: opencitations-references-api
artifact_total: 21
collections:
- collection_type: open
  name: OpenCitations Index REST Authors API
  slug: open-opencitations-authors-api
- collection_type: open
  name: OpenCitations Index REST Authors Citations API
  slug: open-opencitations-citations-api
- collection_type: open
  name: OpenCitations Index REST Authors Editors API
  slug: open-opencitations-editors-api
- collection_type: open
  name: OpenCitations Index REST Authors Metadata API
  slug: open-opencitations-metadata-api
- collection_type: open
  name: OpenCitations Index REST Authors References API
  slug: open-opencitations-references-api
common:
- group: other
  href: https://artifacts.apis.io/opencitations/capabilities/opencitations-capability-edges.yml
  title: OpenCitations Business Capability Map
  type: CapabilityMap
  url: capabilities/opencitations-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://opencitations.net
- group: agent
  href: https://artifacts.apis.io/opencitations/agentic-access/opencitations-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opencitations-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opencitations/security/opencitations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencitations-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opencitations/authentication/opencitations-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencitations-authentication.yml
created: '2024-01-01'
description: OpenCitations is an open science research infrastructure providing free access to scholarly bibliographic and citation data. It offers REST APIs for querying citation networks, DOI-based citation lookups, reference data, and bibliographic metadata from millions of research articles. All data is published under CC0 Public Domain Waiver for unrestricted reuse.
examples:
- key_count: 4
  name: Author Works
  slug: author-works
- key_count: 4
  name: Citation By Oci
  slug: citation-by-oci
- key_count: 4
  name: Citation Count
  slug: citation-count
- key_count: 5
  name: Incoming Citations
  slug: incoming-citations
- key_count: 4
  name: Metadata Lookup
  slug: metadata-lookup
image: https://opencitations.net/static/favicon.ico
jsonld:
- class_count: 24
  name: Opencitations Context
  property_count: 13
  slug: opencitations
layout: provider
modified: '2026-09-16'
name: OpenCitations
nav: Providers
network: true
overview: 'OpenCitations publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authors API, Citations API, Editors API, and 3 more. Tagged areas include Citations, Scholarly, Research, Open Science, and Bibliometrics.


  The OpenCitations catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenCitations'' developer surface includes authentication and 4 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: OpenCitations API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: opencitations-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 28.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.62
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 64.4
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/opencitations/opencitations-2026-06-20T190921.png
security:
- kind: authentication
  name: OpenCitations Authentication
  slug: opencitations-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenCitations Domain Security
  slug: opencitations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opencitations
tags:
- Citations
- Scholarly
- Research
- Open Science
- Bibliometrics
- DOI
- Academic
website: https://opencitations.net
---
