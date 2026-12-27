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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: National Library of Medicine Agentic Access
  operation_count: 9
  slug: national-library-of-medicine-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils
  baseurl_source: declared
  description: Discover database metadata, related records, and citations.
  name: National Library of Medicine Discovery API
  slug: national-library-of-medicine-discovery-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils
  baseurl_source: declared
  description: Manage server-side history sets via the Entrez History server.
  name: National Library of Medicine History API
  slug: national-library-of-medicine-history-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils
  baseurl_source: declared
  description: Retrieve full or summary records from Entrez databases.
  name: National Library of Medicine Retrieve API
  slug: national-library-of-medicine-retrieve-api
- baseURL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils
  baseurl_source: declared
  description: Search Entrez databases for matching records.
  name: National Library of Medicine Search API
  slug: national-library-of-medicine-search-api
artifact_total: 15
collections:
- collection_type: open
  name: NCBI E-utilities Discovery API
  slug: open-national-library-of-medicine-discovery-api
- collection_type: open
  name: NCBI E-utilities Discovery History API
  slug: open-national-library-of-medicine-history-api
- collection_type: open
  name: NCBI E-utilities Discovery Retrieve API
  slug: open-national-library-of-medicine-retrieve-api
- collection_type: open
  name: NCBI E-utilities Discovery Search API
  slug: open-national-library-of-medicine-search-api
- collection_type: open
  name: NCBI E-utilities API
  slug: open-national-library-of-medicine
common:
- group: commercial
  href: https://artifacts.apis.io/national-library-of-medicine/plans/national-library-of-medicine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-library-of-medicine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-library-of-medicine/rate-limits/national-library-of-medicine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-library-of-medicine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-library-of-medicine/finops/national-library-of-medicine-finops.yml
  title: ''
  type: FinOps
  url: finops/national-library-of-medicine-finops.yml
- group: agent
  href: https://artifacts.apis.io/national-library-of-medicine/agentic-access/national-library-of-medicine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-library-of-medicine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-library-of-medicine/security/national-library-of-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-library-of-medicine-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NIH-NLM
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-library-of-medicine-nlm
- group: company
  title: ''
  type: Website
  url: https://www.nlm.nih.gov/
- group: start
  title: ''
  type: Portal
  url: https://www.ncbi.nlm.nih.gov/home/develop/api/
created: '2024-12-03'
description: The National Library of Medicine, part of the National Institutes of Health, is the world's largest biomedical library. It collects, organizes, and provides access to medical literature and information to support research and decision-making in healthcare, including PubMed and ClinicalTrials.gov.
finops:
- has_sources: false
  method: generated
  name: National Library of Medicine Finops
  primary_unit: request
  service_category: API
  slug: national-library-of-medicine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-library-of-medicine.png
layout: provider
modified: '2026-05-19'
name: National Library of Medicine
nav: Providers
network: true
overview: 'National Library of Medicine publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Discovery API, History API, Retrieve API, and 1 more. Tagged areas include Federal Government, Health, Library, and Medicine.


  The National Library of Medicine catalog on APIs.io includes 1 Spectral governance ruleset.


  National Library of Medicine''s developer surface includes developer portal and 8 more developer resources.'
plans:
- name: National Library of Medicine Plans Pricing
  plan_count: 3
  slug: national-library-of-medicine-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: National Library of Medicine Rate Limits
  slug: national-library-of-medicine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: National Library of Medicine API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: national-library-of-medicine-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.45
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/national-library-of-medicine/national-library-of-medicine-2026-06-20T190032.png
security:
- kind: domain-security
  name: National Library of Medicine Domain Security
  slug: national-library-of-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: national-library-of-medicine
tags:
- Federal Government
- Health
- Library
- Medicine
website: https://www.nlm.nih.gov/
---
