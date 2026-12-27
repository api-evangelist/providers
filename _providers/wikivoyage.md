---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Wikivoyage Agentic Access
  operation_count: 24
  slug: wikivoyage-agentic-access
  summary_line: 24 operations · 7 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  description: Create/modify travel guide content (action=edit)
  name: Wikivoyage Edit API
  slug: wikivoyage-edit-api
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  description: Media file metadata for travel images and maps
  name: Wikivoyage Files API
  slug: wikivoyage-files-api
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  description: Travel article revision history and edit statistics
  name: Wikivoyage History API
  slug: wikivoyage-history-api
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  description: Page relationships — language editions and media links
  name: Wikivoyage Links API
  slug: wikivoyage-links-api
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  description: Travel article metadata, HTML, source, create, update
  name: Wikivoyage Pages API
  slug: wikivoyage-pages-api
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  conformant_ops: 1
  description: Read-only data retrieval (action=query) — travel articles, revisions, links, search
  name: Wikivoyage Query API
  slug: wikivoyage-query-api
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  conformant_ops: 0
  description: Individual revision retrieval and comparison
  name: Wikivoyage Revisions API
  slug: wikivoyage-revisions-api
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  conformant_ops: 2
  description: Title and full-text search across Wikivoyage travel articles
  name: Wikivoyage Search API
  slug: wikivoyage-search-api
- baseURL: https://en.wikivoyage.org/w/api.php
  baseurl_source: declared
  description: Wikitext <-> HTML transformation for travel content
  name: Wikivoyage Transforms API
  slug: wikivoyage-transforms-api
artifact_total: 33
collections:
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication API
  slug: open-wikivoyage-authentication-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Edit API
  slug: open-wikivoyage-edit-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Files API
  slug: open-wikivoyage-files-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication History API
  slug: open-wikivoyage-history-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Links API
  slug: open-wikivoyage-links-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Meta API
  slug: open-wikivoyage-meta-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Pages API
  slug: open-wikivoyage-pages-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Parse API
  slug: open-wikivoyage-parse-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Patrol API
  slug: open-wikivoyage-patrol-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Query API
  slug: open-wikivoyage-query-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Revisions API
  slug: open-wikivoyage-revisions-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Search API
  slug: open-wikivoyage-search-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Transforms API
  slug: open-wikivoyage-transforms-api
- collection_type: open
  name: Wikivoyage MediaWiki Action Authentication Upload API
  slug: open-wikivoyage-upload-api
common:
- group: agent
  href: https://artifacts.apis.io/wikivoyage/agentic-access/wikivoyage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wikivoyage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wikivoyage/security/wikivoyage-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wikivoyage-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wikivoyage/security/wikivoyage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wikivoyage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wikivoyage/authentication/wikivoyage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wikivoyage-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.wikivoyage.org
- group: start
  title: ''
  type: Portal
  url: https://en.wikivoyage.org/wiki/Wikivoyage:Welcome,_fellow_Wikivoyagers!
- group: docs
  title: ''
  type: Documentation
  url: https://www.mediawiki.org/wiki/API:Main_page
- group: start
  title: ''
  type: APIPortal
  url: https://api.wikimedia.org/wiki/Main_Page
- group: other
  title: ''
  type: Foundation
  url: https://wikimediafoundation.org/
- group: commercial
  title: CC BY-SA 4.0 (travel article content)
  type: License
  url: https://creativecommons.org/licenses/by-sa/4.0/
- group: other
  title: API Usage Guidelines
  type: Policy
  url: https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_API_Usage_Guidelines
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use
- group: operate
  title: ''
  type: Status
  url: https://www.wikimediastatus.net/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wikimedia
- group: other
  title: Wikivoyage Database Dumps
  type: BulkDownload
  url: https://dumps.wikimedia.org/enwikivoyage/
- group: commercial
  href: https://artifacts.apis.io/wikivoyage/plans/wikivoyage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wikivoyage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wikivoyage/rate-limits/wikivoyage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wikivoyage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wikivoyage/finops/wikivoyage-finops.yml
  title: ''
  type: FinOps
  url: finops/wikivoyage-finops.yml
created: '2026-06-13'
description: 'Wikivoyage is the free, collaboratively written travel guide operated by the non-profit Wikimedia Foundation. It covers travel destinations worldwide with articles on accommodation, sightseeing, local transport, and practical travel advice. Like all Wikimedia projects, Wikivoyage exposes its content through the MediaWiki Action API (/w/api.php) and the MediaWiki Core REST API (/w/rest.php/v1/), enabling developers to query, retrieve, and update travel guide articles programmatically. Content is available in over 20 languages. All APIs are governed by the Wikimedia Foundation API Usage Guidelines: a contactable User-Agent is required, serial (non-parallel) requests are expected for bulk work, and the maxlag parameter must be used by automated clients.'
finops:
- has_sources: false
  method: generated
  name: Wikivoyage Finops
  primary_unit: ''
  service_category: ''
  slug: wikivoyage-finops
  template: true
image: https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Wikivoyage-Logo-v3-icon.svg/120px-Wikivoyage-Logo-v3-icon.svg.png
jsonld:
- class_count: 3
  name: Wikivoyage Mediawiki Action Api Context
  property_count: 34
  slug: wikivoyage-mediawiki-action-api-context
- class_count: 11
  name: Wikivoyage Mediawiki Core Rest Context
  property_count: 45
  slug: wikivoyage-mediawiki-core-rest-context
layout: provider
modified: '2026-06-13'
name: Wikivoyage
nav: Providers
network: true
overview: 'Wikivoyage is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Edit API, Files API, History API, and 6 more. Tagged areas include Travel, Open Data, Public APIs, Open Knowledge, and Travel Guide.


  The Wikivoyage catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Wikivoyage''s developer surface includes authentication, developer portal, documentation, status page, and 14 more developer resources.'
plans:
- name: Wikivoyage Plans Pricing
  plan_count: 1
  slug: wikivoyage-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Wikivoyage Rate Limits
  slug: wikivoyage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Wikivoyage API Rules
  rule_count: 70
  severity_counts:
    error: 59
    hint: 0
    info: 4
    warn: 7
  slug: wikivoyage-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.41
      facet: regulatory
      mean: 13.3
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 26.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.5
    catalog_earned_first_party: 0.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 25.3
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 14.3
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/wikivoyage/wikivoyage-2026-06-20T201502.png
security:
- kind: authentication
  name: Wikivoyage Authentication
  slug: wikivoyage-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Wikivoyage Domain Security
  slug: wikivoyage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wikivoyage Vulnerability Disclosure
  slug: wikivoyage-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wikivoyage
tags:
- Travel
- Open Data
- Public APIs
- Open Knowledge
- Travel Guide
- Tourism
- Media Wiki
- Non-Profit
website: https://www.wikivoyage.org
---
