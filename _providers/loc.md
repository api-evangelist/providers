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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Library of Congress Agentic Access
  operation_count: 127
  slug: loc-agentic-access
  summary_line: 127 operations
api_count: 11
apis:
- description: The Chronicling America API provides access to the historic American newspapers collection digitized by the Library of Congress and its partners. Endpoints allow searching and retrieving pages, titles
  name: Chronicling America API
  slug: chronicling-america-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns amendment data from the API
  name: Library of Congress Amendments API
  slug: loc-amendments-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns bill data from the API
  name: Library of Congress Bill API
  slug: loc-bill-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns bound Congressional Record data from the API
  name: Library of Congress Bound Congressional Record API
  slug: loc-bound-congressional-record-api
- baseURL: https://www.loc.gov
  baseurl_source: spec
  description: Browse and access digital collections
  name: Library of Congress Collections API
  slug: loc-collections-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns committee data from the API
  name: Library of Congress Committee API
  slug: loc-committee-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns committee meeting data from the API
  name: Library of Congress Committee Meeting API
  slug: loc-committee-meeting-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns committee print data from the API
  name: Library of Congress Committee Print API
  slug: loc-committee-print-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns committee report data from the API
  name: Library of Congress Committee Report API
  slug: loc-committee-report-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns congress and congressional sessions data from the API
  name: Library of Congress API
  slug: loc-congress-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns Congressional Record data from the API
  name: Library of Congress Congressional Record API
  slug: loc-congressional-record-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns Congressional Research Service (CRS) report data from the API
  name: Library of Congress Crsreport API
  slug: loc-crsreport-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns daily Congressional Record data from the API
  name: Library of Congress Daily Congressional Record API
  slug: loc-daily-congressional-record-api
- baseURL: https://www.loc.gov
  baseurl_source: spec
  description: Browse items by format type
  name: Library of Congress Formats API
  slug: loc-formats-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns hearing data from the API
  name: Library of Congress Hearing API
  slug: loc-hearing-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns House communication data from the API
  name: Library of Congress House Communication API
  slug: loc-house-communication-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns House requirement data from the API
  name: Library of Congress House Requirement API
  slug: loc-house-requirement-api
- baseURL: /v3
  baseurl_source: spec
  description: '[BETA] Returns House of Representatives roll call vote data from the API'
  name: Library of Congress House Vote API
  slug: loc-house-vote-api
- baseURL: https://www.loc.gov
  baseurl_source: spec
  description: Access individual item details
  name: Library of Congress Items API
  slug: loc-items-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns member data from the API
  name: Library of Congress Member API
  slug: loc-member-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns nomination data from the API
  name: Library of Congress Nomination API
  slug: loc-nomination-api
- baseURL: https://www.loc.gov
  baseurl_source: spec
  description: Search across all loc.gov digital collections
  name: Library of Congress Search API
  slug: loc-search-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns Senate communication data from the API
  name: Library of Congress Senate Communication API
  slug: loc-senate-communication-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns summaries data from the API
  name: Library of Congress Summaries API
  slug: loc-summaries-api
- baseURL: /v3
  baseurl_source: spec
  description: Returns treaty data from the API
  name: Library of Congress Treaty API
  slug: loc-treaty-api
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: declared
  description: The Issues API from Library of Congress — 1 operation(s) for issues.
  name: Library of Congress Issues API
  slug: loc-issues-api
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: declared
  description: The Pages API from Library of Congress — 1 operation(s) for pages.
  name: Library of Congress Pages API
  slug: loc-pages-api
- baseURL: https://www.loc.gov
  baseurl_source: contract
  description: The Resources API from Library of Congress — 1 operation(s) for resources.
  name: Library of Congress Resources API
  slug: loc-resources-api
- baseURL: https://chroniclingamerica.loc.gov
  baseurl_source: declared
  conformant_ops: 1
  description: The Titles API from Library of Congress — 3 operation(s) for titles.
  name: Library of Congress Titles API
  slug: loc-titles-api
artifact_total: 64
collections:
- collection_type: open
  name: Congress.gov amendments API
  slug: open-loc-amendments-api
- collection_type: open
  name: Congress.gov amendments bill API
  slug: open-loc-bill-api
- collection_type: open
  name: Congress.gov amendments bound-congressional-record API
  slug: open-loc-bound-congressional-record-api
- collection_type: open
  name: Congress.gov amendments collections API
  slug: open-loc-collections-api
- collection_type: open
  name: Congress.gov amendments committee API
  slug: open-loc-committee-api
- collection_type: open
  name: Congress.gov amendments committee-meeting API
  slug: open-loc-committee-meeting-api
- collection_type: open
  name: Congress.gov amendments committee-print API
  slug: open-loc-committee-print-api
- collection_type: open
  name: Congress.gov amendments committee-report API
  slug: open-loc-committee-report-api
- collection_type: open
  name: .gov amendments congress API
  slug: open-loc-congress-api
- collection_type: open
  name: Congress.gov amendments congressional-record API
  slug: open-loc-congressional-record-api
- collection_type: open
  name: Congress.gov amendments crsreport API
  slug: open-loc-crsreport-api
- collection_type: open
  name: Congress.gov amendments daily-congressional-record API
  slug: open-loc-daily-congressional-record-api
- collection_type: open
  name: Congress.gov amendments formats API
  slug: open-loc-formats-api
- collection_type: open
  name: Congress.gov amendments hearing API
  slug: open-loc-hearing-api
- collection_type: open
  name: Congress.gov amendments house-communication API
  slug: open-loc-house-communication-api
- collection_type: open
  name: Congress.gov amendments house-requirement API
  slug: open-loc-house-requirement-api
- collection_type: open
  name: Congress.gov amendments house-vote API
  slug: open-loc-house-vote-api
- collection_type: open
  name: Congress.gov amendments items API
  slug: open-loc-items-api
- collection_type: open
  name: Congress.gov amendments member API
  slug: open-loc-member-api
- collection_type: open
  name: Congress.gov amendments nomination API
  slug: open-loc-nomination-api
- collection_type: open
  name: Congress.gov amendments search API
  slug: open-loc-search-api
- collection_type: open
  name: Congress.gov amendments senate-communication API
  slug: open-loc-senate-communication-api
- collection_type: open
  name: Congress.gov amendments summaries API
  slug: open-loc-summaries-api
- collection_type: open
  name: Congress.gov amendments treaty API
  slug: open-loc-treaty-api
common:
- group: other
  href: https://artifacts.apis.io/loc/capabilities/loc-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/loc-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/LibraryOfCongress/api.congress.gov/issues
- group: agent
  href: https://artifacts.apis.io/loc/agentic-access/loc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/loc/security/loc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loc/security/loc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/loc/authentication/loc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loc-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.loc.gov
- group: docs
  title: ''
  type: Documentation
  url: https://www.loc.gov/apis/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/LibraryOfCongress
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/library-of-congress
- group: company
  title: ''
  type: Blog
  url: https://blogs.loc.gov/thesignal/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.loc.gov/apis/
- group: operate
  title: ''
  type: StatusPage
  url: https://uptime.com/upstatus/loc.gov
- group: other
  title: ''
  type: X
  url: https://twitter.com/librarycongress
- group: commercial
  href: https://artifacts.apis.io/loc/plans/loc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/loc/rate-limits/loc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loc/finops/loc-finops.yml
  title: ''
  type: FinOps
  url: finops/loc-finops.yml
created: '2026-06-13'
description: The Library of Congress is the largest library in the world and the research arm of the US Congress. It provides REST APIs for accessing digitized collections, Congress.gov legislative data, bibliographic records, historic newspapers via Chronicling America, maps, photographs, manuscripts, and historical government documents. The loc.gov JSON API requires no authentication, while the Congress.gov API requires a free API key.
examples:
- key_count: 6
  name: Library of Congress Congress Gov Examples
  slug: loc-congress-gov-examples
finops:
- has_sources: false
  method: generated
  name: Library of Congress Finops
  primary_unit: ''
  service_category: ''
  slug: loc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loc.png
json_schemas:
- name: Congress.gov API Schemas
  property_count: 0
  slug: loc-congress-gov
jsonld:
- class_count: 11
  name: Loc Context
  property_count: 26
  slug: loc-context
layout: provider
modified: '2026-09-16'
name: Library of Congress
nav: Providers
network: true
overview: 'Library of Congress publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Amendments API, Bill API, Bound Congressional Record API, and 26 more. Tagged areas include Library, Government, Congress, Legislative, and Digital Collections.


  The Library of Congress catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Library of Congress'' developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Library of Congress Plans Pricing
  plan_count: 3
  slug: loc-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Library of Congress Rate Limits
  slug: loc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Library of Congress — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 3
  slug: loc-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 18.4
      score: 22.5
      weight: 0.15
    base: 36.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 63.7
    developer_ergonomics: 31.0
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 28.6
      derived: 0
      marker_coverage: 0.0
      total: 28
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/loc/loc-2026-06-20T184630.png
security:
- kind: authentication
  name: Library of Congress Authentication
  slug: loc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Library of Congress Domain Security
  slug: loc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Library of Congress Vulnerability Disclosure
  slug: loc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loc
tags:
- Library
- Government
- Congress
- Legislative
- Digital Collections
- Newspapers
- Maps
- Bibliographic Records
- Historical Documents
website: https://www.loc.gov
---
